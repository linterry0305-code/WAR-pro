from __future__ import annotations

from war_pro.data import GovernedSnapshot, ValidationStatus
from war_pro.platform import ContractError

from .models import CoverageDeclaration, EvidenceItem, EvidencePackage, GapDeclaration

GOVERNED_SNAPSHOT_CONTRACT_VERSION = "war-pro/data/governed-snapshot/1.0"
EVIDENCE_PACKAGE_CONTRACT_VERSION = "war-pro/evidence/evidence-package/1.0"


class EvidencePackageGenerator:
    """Read-only conversion of one valid governed Snapshot into source facts."""

    def generate(self, governed_snapshot: GovernedSnapshot) -> EvidencePackage:
        if not isinstance(governed_snapshot, GovernedSnapshot):
            raise ContractError("Evidence requires a GovernedSnapshot")
        if governed_snapshot.validation.overall_status is not ValidationStatus.VALID:
            raise ContractError("Evidence requires a Snapshot with valid validation status")

        source = governed_snapshot.source
        snapshot = governed_snapshot.snapshot
        record = governed_snapshot.record
        item = EvidenceItem(
            item_id=f"evidence-{record.record_id}",
            snapshot_id=snapshot.snapshot_id,
            source_id=source.source_id,
            source_name=source.name,
            acquisition_time=snapshot.retrieved_at,
            source_contract_version=GOVERNED_SNAPSHOT_CONTRACT_VERSION,
            content_hash=snapshot.content_hash,
            record_id=record.record_id,
            record_type=record.record_type,
            observation=record.payload,
        )
        coverage = CoverageDeclaration(
            covered=(
                "source_identity",
                "source_endpoint",
                "snapshot_provenance",
                "snapshot_validation_status",
                "twse_market_index_dataset",
            ),
            not_covered=(
                "ai_analysis",
                "global_market_data",
                "individual_security_analysis",
                "investment_decision",
                "knowledge",
                "otc_market_data",
            ),
        )
        gaps = (
            GapDeclaration("global_market_data_unavailable", "This Snapshot does not include global-market data."),
            GapDeclaration("individual_security_analysis_unsupported", "This Evidence package does not analyse individual securities."),
            GapDeclaration("knowledge_unavailable", "Knowledge is intentionally independent and not included."),
            GapDeclaration("otc_market_data_unavailable", "This Snapshot does not include Taiwan OTC-market data."),
        )
        return EvidencePackage(
            package_id=f"evidence-package-{snapshot.snapshot_id}",
            generated_at=snapshot.retrieved_at,
            contract_version=EVIDENCE_PACKAGE_CONTRACT_VERSION,
            items=(item,),
            coverage=coverage,
            gaps=gaps,
        )
