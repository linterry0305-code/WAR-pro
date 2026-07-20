from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum

from war_pro.platform import NotFoundError

from .integrity import IntegrityStatus
from .repository import InMemoryDataCatalog


class ValidationStatus(StrEnum):
    VALID = "valid"
    INCOMPLETE = "incomplete"
    INVALID = "invalid"
    MISSING_REFERENCE = "missing_reference"
    DUPLICATE_IDENTIFIER = "duplicate_identifier"
    CONTRACT_VIOLATION = "contract_violation"


class ValidationStage(StrEnum):
    CONTRACT = "contract_validation"
    REFERENCE = "reference_validation"
    INTEGRITY = "integrity_validation"
    AGGREGATION = "aggregation"


class ValidationStageStatus(StrEnum):
    PASSED = "passed"
    INCOMPLETE = "incomplete"
    INVALID = "invalid"
    MISSING_REFERENCE = "missing_reference"
    DUPLICATE_IDENTIFIER = "duplicate_identifier"
    CONTRACT_VIOLATION = "contract_violation"
    NOT_EVALUATED = "not_evaluated"


@dataclass(frozen=True, slots=True)
class ValidationFinding:
    code: ValidationStatus
    stage: ValidationStage
    message: str


@dataclass(frozen=True, slots=True)
class ValidationStageResult:
    stage: ValidationStage
    status: ValidationStageStatus
    findings: tuple[ValidationFinding, ...] = ()


@dataclass(frozen=True, slots=True)
class ValidationReport:
    validation_timestamp: datetime
    target_snapshot_id: str
    validation_version: str
    stages: tuple[ValidationStageResult, ...]
    overall_status: ValidationStatus
    findings: tuple[ValidationFinding, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "validation_timestamp": self.validation_timestamp.isoformat(),
            "target_snapshot_id": self.target_snapshot_id,
            "validation_version": self.validation_version,
            "stages": [
                {
                    "stage": result.stage.value,
                    "status": result.status.value,
                    "findings": [
                        {"code": finding.code.value, "stage": finding.stage.value, "message": finding.message}
                        for finding in result.findings
                    ],
                }
                for result in self.stages
            ],
            "overall_status": self.overall_status.value,
            "findings": [
                {"code": finding.code.value, "stage": finding.stage.value, "message": finding.message}
                for finding in self.findings
            ],
        }


_INTEGRITY_TO_VALIDATION = {
    IntegrityStatus.PASSED: ValidationStatus.VALID,
    IntegrityStatus.DUPLICATE_IDENTIFIER: ValidationStatus.DUPLICATE_IDENTIFIER,
    IntegrityStatus.MISSING_REFERENCE: ValidationStatus.MISSING_REFERENCE,
    IntegrityStatus.INVALID_SNAPSHOT: ValidationStatus.INVALID,
    IntegrityStatus.CONTRACT_VIOLATION: ValidationStatus.CONTRACT_VIOLATION,
}

_STAGE_STATUS = {
    ValidationStatus.VALID: ValidationStageStatus.PASSED,
    ValidationStatus.INCOMPLETE: ValidationStageStatus.INCOMPLETE,
    ValidationStatus.INVALID: ValidationStageStatus.INVALID,
    ValidationStatus.MISSING_REFERENCE: ValidationStageStatus.MISSING_REFERENCE,
    ValidationStatus.DUPLICATE_IDENTIFIER: ValidationStageStatus.DUPLICATE_IDENTIFIER,
    ValidationStatus.CONTRACT_VIOLATION: ValidationStageStatus.CONTRACT_VIOLATION,
}

_SEVERITY = {
    ValidationStatus.VALID: 0,
    ValidationStatus.INCOMPLETE: 1,
    ValidationStatus.INVALID: 2,
    ValidationStatus.MISSING_REFERENCE: 3,
    ValidationStatus.DUPLICATE_IDENTIFIER: 4,
    ValidationStatus.CONTRACT_VIOLATION: 5,
}


class DataValidationPipeline:
    """A deterministic, read-only validation flow over the Data Catalog."""

    def __init__(self, catalog: InMemoryDataCatalog, validation_version: str = "0.1") -> None:
        self._catalog = catalog
        self._validation_version = validation_version

    def validate(
        self, snapshot_id: str, payload: bytes, validation_timestamp: datetime
    ) -> ValidationReport:
        contract_findings: tuple[ValidationFinding, ...] = ()
        if not isinstance(snapshot_id, str) or not snapshot_id.strip():
            contract_findings = (
                ValidationFinding(
                    ValidationStatus.CONTRACT_VIOLATION,
                    ValidationStage.CONTRACT,
                    "snapshot_id must be a non-empty string",
                ),
            )
        elif not isinstance(payload, bytes):
            contract_findings = (
                ValidationFinding(
                    ValidationStatus.CONTRACT_VIOLATION,
                    ValidationStage.CONTRACT,
                    "snapshot payload must be bytes",
                ),
            )
        elif not isinstance(validation_timestamp, datetime):
            contract_findings = (
                ValidationFinding(
                    ValidationStatus.CONTRACT_VIOLATION,
                    ValidationStage.CONTRACT,
                    "validation_timestamp must be a datetime",
                ),
            )
        contract_result = ValidationStageResult(
            ValidationStage.CONTRACT,
            ValidationStageStatus.CONTRACT_VIOLATION if contract_findings else ValidationStageStatus.PASSED,
            contract_findings,
        )

        if contract_findings:
            return self._report_with_skipped_stages(
                snapshot_id, validation_timestamp, contract_result, ValidationStatus.CONTRACT_VIOLATION
            )

        try:
            snapshot = self._catalog.get_snapshot(snapshot_id)
            self._catalog.get_source(snapshot.source_id)
        except NotFoundError as exc:
            finding = ValidationFinding(
                ValidationStatus.MISSING_REFERENCE, ValidationStage.REFERENCE, str(exc)
            )
            reference_result = ValidationStageResult(
                ValidationStage.REFERENCE, ValidationStageStatus.MISSING_REFERENCE, (finding,)
            )
            return self._report_with_skipped_stages(
                snapshot_id, validation_timestamp, contract_result, ValidationStatus.MISSING_REFERENCE, reference_result
            )

        if snapshot.status == "partial":
            finding = ValidationFinding(
                ValidationStatus.INCOMPLETE,
                ValidationStage.REFERENCE,
                "snapshot status is partial",
            )
            reference_result = ValidationStageResult(
                ValidationStage.REFERENCE, ValidationStageStatus.INCOMPLETE, (finding,)
            )
            return self._report_with_skipped_stages(
                snapshot_id, validation_timestamp, contract_result, ValidationStatus.INCOMPLETE, reference_result
            )
        if snapshot.status != "validated":
            finding = ValidationFinding(
                ValidationStatus.INVALID,
                ValidationStage.REFERENCE,
                f"snapshot status is invalid: {snapshot.status}",
            )
            reference_result = ValidationStageResult(
                ValidationStage.REFERENCE, ValidationStageStatus.INVALID, (finding,)
            )
            return self._report_with_skipped_stages(
                snapshot_id, validation_timestamp, contract_result, ValidationStatus.INVALID, reference_result
            )

        reference_result = ValidationStageResult(ValidationStage.REFERENCE, ValidationStageStatus.PASSED)
        integrity = self._catalog.verify_snapshot_integrity(snapshot_id, payload)
        integrity_status = _INTEGRITY_TO_VALIDATION[integrity.status]
        integrity_findings = tuple(
            ValidationFinding(integrity_status, ValidationStage.INTEGRITY, message)
            for message in integrity.messages
        )
        integrity_result = ValidationStageResult(
            ValidationStage.INTEGRITY, _STAGE_STATUS[integrity_status], integrity_findings
        )
        overall = max(
            (ValidationStatus.VALID, integrity_status), key=lambda status: _SEVERITY[status]
        )
        aggregation_result = ValidationStageResult(
            ValidationStage.AGGREGATION, _STAGE_STATUS[overall], integrity_findings
        )
        return ValidationReport(
            validation_timestamp=validation_timestamp,
            target_snapshot_id=snapshot_id,
            validation_version=self._validation_version,
            stages=(contract_result, reference_result, integrity_result, aggregation_result),
            overall_status=overall,
            findings=integrity_findings,
        )

    def _report_with_skipped_stages(
        self,
        snapshot_id: str,
        validation_timestamp: datetime,
        contract_result: ValidationStageResult,
        overall: ValidationStatus,
        reference_result: ValidationStageResult | None = None,
    ) -> ValidationReport:
        reference = reference_result or ValidationStageResult(
            ValidationStage.REFERENCE, ValidationStageStatus.NOT_EVALUATED
        )
        integrity = ValidationStageResult(ValidationStage.INTEGRITY, ValidationStageStatus.NOT_EVALUATED)
        findings = contract_result.findings + reference.findings
        aggregation = ValidationStageResult(
            ValidationStage.AGGREGATION, _STAGE_STATUS[overall], findings
        )
        return ValidationReport(
            validation_timestamp=validation_timestamp,
            target_snapshot_id=snapshot_id,
            validation_version=self._validation_version,
            stages=(contract_result, reference, integrity, aggregation),
            overall_status=overall,
            findings=findings,
        )
