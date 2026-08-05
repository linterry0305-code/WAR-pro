# IR-091 — Review of ET-066-R1 (Resume Packaging-Time Dependency Offline Security Review and SBOM Evidence)

| Field | Value |
|---|---|
| Review tier | **Session-level — explicitly not an organization-independent review** (same session as ET-066-R1's own execution; no fresh-session gate check performed) |
| Subject | `tasks/ET-066-R1-resume-packaging-time-dependency-offline-security-review-and-sbom-evidence-execution-record.md` and `evidence/et-066-r1/**` |

## 1. Seven-package closure

Re-checked against `packaging-time-dependency-inventory.json`: 7 entries, matches ET-066 §4 fixed scope exactly, `pip check` clean. **Confirmed.**

## 2. Tool/DB identity

`tool-and-db-status.json`'s three hashes (grype.exe, syft.exe, vulnerability.db) match the ET-033/034/066 chain exactly. **Confirmed, no discrepancy.**

## 3. §4.6 Reuse Authorization

The Product Owner's decision is recorded verbatim in both the Execution Record §1 and `tool-and-db-status.json`. It cites the correct predicate facts (identity verified, hash chain intact, staleness-only Stop Condition, ET-067 §4.6 applicability, IR-090 approval) and is the first disclosed exercise of §4.6 in this Repository, consistent with IR-090 §13/§16/§17's own statement that the mechanism was approved as policy text but not yet exercised. **No blocking condition.**

## 4. Freshness override

`GRYPE_DB_MAX_ALLOWED_BUILT_AGE=336h0m0s` is bounded (14 days) and exceeds the DB's measured age (~312.83h / ~13 days) by a small, disclosed margin, rather than disabling the age check unboundedly. The pre-override `grype db status` re-check (`valid:false`, exit 1) is retained in evidence, proving the Stop Condition was genuinely present and only then overridden by explicit authorization — not silently avoided. **No blocking condition.**

## 5. Manifest-filename remediation (§3 of the Execution Record)

This is the one procedural deviation from ET-066's original Work Order plan. It was: (a) discovered through actual execution, not assumed; (b) disclosed to the Product Owner before any repository file was created to work around it; (c) resolved only after an explicit "A" decision; (d) implemented as an additive, hash-documented companion file, not a silent rename or deletion of the canonical manifest. This matches the Repository's own disclosed-judgment-call discipline (the same discipline §4.6 itself embodies). **No blocking condition**, but flagged as a **residual item**: the underlying ET-066 Work Order / Evidence Contract text still names `packaging-time-dependencies.txt` as if it were directly Syft-consumable, which is not accurate for Syft 1.44.0's filename-based cataloger behavior. A future GOV-tier correction to that Work Order text (or to ET-067's canonical-pipeline description) would be worth making, but is out of scope for this ET.

## 6. SBOM / scan results

7 artifacts, exact match to the manifest; `matches: []`; both tool invocations exited 0 with parseable JSON. **Confirmed.**

## 7. Offline execution / no network

No download, update, or acquisition flags were set; `GRYPE_DB_AUTO_UPDATE=false`, `GRYPE_CHECK_FOR_APP_UPDATE=false`, `SYFT_CHECK_FOR_APP_UPDATE=false` were set for every invocation. **Confirmed.**

## 8. Evidence hashes

All 9 files in `evidence/et-066-r1/` are cross-referenced in `sha256.json`; independently re-verified by this review by direct re-hash. **All match.**

## 9. Authorized File Boundary

Only `tasks/ET-066-R1-*.md`, `tasks/IR-091-*.md`, `evidence/et-066-r1/**` were created. `evidence/et-066/` (ET-066's own record), `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, all `adr/*`, `RCR-007`, and the external asset store were not modified. `git status` confirms only these additions plus the pre-existing untracked `wheelhouse/`. **Confirmed.**

## 10. Completion language

No prohibited claim ("release-ready," "RB-6/7/10 discharged," etc.) appears anywhere in the Execution Record or evidence set. **Confirmed.**

## 11. Release-readiness boundary

This review, like IR-088 before it, **does not discharge, close, or advance** any Release Blocker (RB-6, RB-7, RB-10) and does not make any release-readiness declaration. Discharge of RB-6/RB-7, and narrowing of RB-10, remains a separate, future GOV reconciliation task that would need to cite this ET's evidence.

## 12. Decision

**No blocking condition.** ET-066-R1 is Complete as engineering evidence for REQ-12216. This review is session-level only; an organization-independent review (analogous to IR-090's relationship to IR-089) has not been performed and would be needed before this evidence could support a GOV reconciliation discharging RB-6/RB-7 or narrowing RB-10.

## 13. What This Review Does Not Prove

Does not certify release readiness. Does not discharge RB-6, RB-7, or RB-10. Does not certify that the manifest-filename remediation in §5 is the only correct or permanent fix — only that it was disclosed, authorized, and produced verifiably correct output this session. Does not perform independent, fresh-session re-derivation of every value (consistent with its own stated session-level tier).
