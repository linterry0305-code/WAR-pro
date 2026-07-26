# IR-042-B - ET-047-A Contract/Schema Amendment Review

## Document metadata

| Field | Value |
|---|---|
| Status | Approved |
| Date | 2026-07-24 |
| Review scope | ET-047-A Contract/Schema manifest amendment only |
| Reviewed authorities | RCR-005; ADR-0009 Accepted; ADR-0010 Accepted; ET-047-A work order and execution record; GOV-001; KREP-V02-CONTRACT-001 v1.1; `knowledge_repository_manifest` schema v1.1 |
| Review method | New independent review of currently retained Repository evidence |
| Historical-evidence boundary | This record completes the previously pending IR-042-B gate. It uses its actual execution date and is not a reconstruction, backfill, or replacement of any absent historical review artifact. |

## Decision

**Approved.** ET-047-A correctly implements the accepted ADR-0010 manifest materialization amendment within its authorized Contract/Schema-only scope.

This approval closes the pending IR-042-B authorization gate identified by GOV-004. It does not accept ADR-0011, authorize ET-047-B, or resume ET-048.

## Findings

### 1. ADR-0010 materialization boundary: PASS

The Contract and manifest schema define the sole manifest authority as `war_pro/knowledge_repository/manifest.json`. They reject alternate selection by current directory, environment, caller input, scanning, fallback, or network lookup.

Each manifest entry adds the constrained, ID-shaped locators `knowledge_artifact` and `source_artifact`. The Contract retains the runtime-only duties that JSON Schema cannot prove: exact ID/path equality, regular-file validation, rejection of any symlink path chain, and containment beneath the fixed `war_pro/knowledge_repository` root. Absolute paths, traversal, platform-specific escape forms, remote references, and network acquisition remain prohibited.

`manifest_digest` is consistently defined as lowercase SHA-256 of UTF-8 RFC 8785 JCS serialization of the complete parsed manifest after removing only the top-level `manifest_digest` property. This is the sole self-reference exclusion; authored array order and every other member remain material.

### 2. Contract/Schema consistency: PASS

KREP-V02-CONTRACT-001 is version 1.1.0 and identifies `knowledge_repository_manifest` 1.1 as the amended schema. The schema fixes `contract_version` to `war-pro/knowledge/repository-manifest/1.1`, requires both new artifact-reference fields, and constrains their portable reference syntax. Draft 2020-12 meta-schema validation and synthetic valid/invalid traversal cases pass.

### 3. Requirements and prior architecture decisions: PASS

The amendment adds materialization detail only. It does not alter REQ-12101..12109, ADR-0009 selector behavior, effective-period semantics, lifecycle eligibility, hybrid-receipt ownership, error behavior, or the no-network / deterministic / fail-closed principles. GOV-001 preserves the requirements baseline and records ET-047-A as Contract/Schema design only.

### 4. Scope boundary: PASS

The ET-047-A work order, execution record, ADR-0010 acceptance record, and the tracked working-tree diff show no Runtime, loader, file-I/O, integration, API, dependency, implementation-test, or release change. ET-048 remains blocked pending this review and a new preflight evaluation.

### 5. Evidence-chain reconciliation: PASS

GOV-004 correctly distinguished the absent historical IR-040, IR-042, and IR-042-A artifacts from the live, pending IR-042-B gate. This record resolves only that live gate and does not assert that any other absent review file exists.

## Verification

| Check | Result |
|---|---|
| `HEAD`, `main`, `origin/main`, and annotated `v0.1.0^{}` baseline | Pass: `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Manifest schema JSON parse and Draft 2020-12 meta-schema validation | Pass |
| Synthetic manifest valid case and traversal-rejection case | Pass |
| Contract, ADR-0010, ET-047-A, GOV-001, and GOV-004 cross-reference consistency | Pass |
| Reviewed Markdown trailing whitespace | Pass |
| `git diff --check` | Pass |
| Tracked Runtime, test, project, and requirements-file changes in the ET-047-A scope | None found |

## Authorization outcome

1. **IR-042-B is complete and Approved.** The ET-047-A amendment-review gate is no longer the active authorization-chain blocker.
2. **ADR-0011 remains Proposed.** It may now enter its separate Accepted procedure; this review does not accept it.
3. **ET-047-B remains unexecuted and unauthorized** until ADR-0011 is independently accepted.
4. **ET-048 remains Blocked.** It cannot resume until ET-047-B is completed, independently reviewed, and a new preflight evaluation explicitly authorizes resumption.

## Non-changes

- No Contract, Schema, ADR technical decision, requirement, Runtime, test, dependency, API, or release artifact is changed by this review.
- No historical review is created, backdated, reconstructed, or represented as retained Repository evidence when it is absent.
- No commit, push, tag, or publication action is performed.
