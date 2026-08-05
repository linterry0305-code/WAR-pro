# IR-090 — Organization-Independent Review of ET-067

## Security Asset Lifecycle Strategy

| Field | Value |
|---|---|
| Status | Complete — **organization-independent** |
| Review type | Organization-independent review |
| Object under review | ET-067 Work Order, ET-067 Execution Record, IR-089 |
| Same session as ET-067's own authoring | **No** |
| Reviewing agent | Fresh session/instance; no transcript continuity with the session that authored ET-067, its Execution Record, or IR-089 |

## 1. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did this review's author write ET-067? | No |
| 2 | Did this review's author write the ET-067 Execution Record? | No |
| 3 | Did this review's author write IR-089? | No |
| 4 | Transcript continuity with the session that created ET-067? | No — separate session |
| 5 | Participation in ET-066 engineering execution? | No |
| 6 | Are ET-067's conclusions known from memory rather than the Repository? | No — every finding below was re-derived from Repository files and re-run commands, not recalled |

Gate passed. This satisfies the independence bar this Repository's own precedent requires for organization-independent status (IR-030 for ET-035; IR-075/IR-079/IR-086/IR-087 generally), and the specific gap IR-089 §0 and §12 named: *"A future organization-independent review of ET-067 remains required before this Strategy is treated as fully ratified Repository policy... and in particular before any future ET... relies on §4.6/§4.7's disclosed-judgment-call mechanism."* This document is that review.

## 2. Repository Baseline

| Check | Value |
|---|---|
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD full SHA | `63f662b01e62cf9e88003016c7d1bdde7aa6c1a3` |
| HEAD subject | `docs(et-067): define security asset lifecycle strategy` |
| HEAD parent | `82774ae456a15b8d3162d8ef981845746dede7fa` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 46 ahead / 0 behind |
| `git status --short` | exactly `?? wheelhouse/` |
| `git diff --stat` / `git diff --cached --stat` | both empty |
| `git diff --check` | clean, exit 0 |

No untracked or modified file other than the pre-existing, deliberately untracked `wheelhouse/` (ET-030) was present. Working-tree Stop Condition not triggered.

## 3. Commit Object Verification

| Commit | Subject | Files changed | Verified against |
|---|---|---|---|
| `82774ae` | `docs(et-066): record blocked packaging security scan attempt` | 10 files: ET-066 Work Order, Execution Record, IR-088, and 7 files under `evidence/et-066/**` | Matches ET-066 Execution Record §9's own boundary statement exactly |
| `63f662b` (HEAD) | `docs(et-067): define security asset lifecycle strategy` | exactly 3 files: ET-067 Work Order, Execution Record, IR-089 | Matches ET-067 Work Order §6 Authorized File Boundary exactly — no drift |

`git rev-list --left-right --count origin/main...HEAD` → `0  46` (0 commits on `origin/main` not in `HEAD`, 46 on `HEAD` not in `origin/main`). No push has occurred; none is made by this review.

## 4. Authorized File Verification

`git diff --name-only 9d6dd9cf71b63bd033131ce73e207433bddf6de1..HEAD -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md adr/ desktop_app/ tests/ pyproject.toml` → **empty**, re-run fresh in this review's own session against the current `HEAD`. Independently grepped `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` for the literal strings `ET-067` and `ET-066`: **zero hits in either file**, re-run fresh. ET-067's own claim (Execution Record §5, §7) that it makes no Catalog or Traceability Matrix change is confirmed from the files' actual current content, not from the Execution Record's own assertion.

## 5. Architecture Review

Read ET-067 Execution Record §4.1–§4.20 in full. All twenty subsections define process/evidence criteria only — acquisition-authorization shape, hash-match rules, offline-invocation requirement, evidence retention, a disclosed-judgment-call mechanism for stale-database reuse. None prescribes a GUI toolkit, packaging mode, dependency closure, or interface change to the shipped product. `adr/` has zero files created or modified in the `9d6dd9c..HEAD` range (§4). GOV-003's own rule — *"Raise an ADR if the change affects Architecture or a layer dependency; otherwise record the decision in the relevant specification revision"* (verified verbatim against `spec/governance/requirement-change-process.md`) — is correctly not triggered: this Strategy affects neither.

## 6. Requirements Review

- `spec/04-requirements-catalog.md` unmodified in this range (§4).
- REQ-12216 verified verbatim at `tasks/RCR-007-windows-desktop-mvp-authorization.md` line 44: *"The v0.3.0 release binary and any newly introduced packaging-time dependency SHALL complete an offline security/dependency review before release."*
- ET-067 §4.20 explicitly disclaims implementing, advancing, or discharging REQ-12216, RB-6, RB-7, or RB-10. No Catalog text anywhere states otherwise.
- No new Requirement ID exists anywhere in the `9d6dd9c..HEAD` diff.

## 7. Traceability Review

`spec/governance/traceability-matrix.md` is unmodified in this range (§4). Its most recent entry (v1.21.0, GOV-019) already records RB-10's remaining constituents as REQ-12214 and REQ-12216, RB-6/RB-7 Standing, and v0.3.0 not release-ready — unchanged and uncontradicted by ET-066 or ET-067.

## 8. Governance Review

GOV-003's normative process (steps 1–7, read in full from `spec/governance/requirement-change-process.md`) was checked against ET-067's own Stop-Condition Pre-Check (Work Order §3) and confirmed correctly applied: no architecture/layer-dependency impact, so no ADR was required, and the decision was instead recorded in a documentation-only ET — the same vehicle this Repository's own precedent (ET-031/IR-026, ET-035/IR-030) already used and had organization-independently ratified for structurally identical governance-strategy work before ET-067 existed.

**Novel policy decision, checked for concealment:** ET-067 §4.7 adopts Grype's manufacturer-default 5-day database-age threshold as binding Repository policy, and §4.6 introduces a disclosed-Product-Owner-judgment-call gate for reusing a stale-but-hash-identical database. This is the one point in the document that sets new policy rather than merely restating precedent. It is not concealed: §4.7's own text states plainly that adopting the manufacturer default as Repository baseline "is the specific decision this ET makes," and §4.6 is named as mirroring, one layer earlier, the already-established disclosed-judgment-call discipline this Repository used for RB-1/RB-5 (GOV-016) and RB-8 (GOV-019). No hidden policy found.

## 9. Precedent Citation Verification (ET-031 / ET-033 / ET-034 / ET-035 / ET-037 / ET-066 / IR-088 / GOV-003 / ADR-0012 / RCR-007)

Each document was read in full from its primary source and cross-checked against ET-067's citation of it:

| Cited document | ET-067's claim | Verified |
|---|---|---|
| `tasks/ET-031-dependency-security-evidence-strategy.md` | Documentation-only governance ET pattern (scan-scope, permitted modes, authorization boundary, evidence retention, completion language; no code/architecture/requirement change) | Confirmed by direct read |
| `tasks/ET-035-dependency-freshness-governance-strategy.md` | "Direct structural twin" for a different evidence domain | Confirmed — identical shape: objective/boundary, permitted modes, authorization/disclosure, evaluation trigger, evidence retention/completion language |
| `tasks/ET-033-approved-offline-security-asset-acquisition.md` / `tasks/ET-034-offline-dependency-security-scan-closure-and-evidence-consolidation.md` | Establish the acquisition/revalidation procedure this Strategy generalizes | Confirmed — asset identity hashes (`grype.exe` `752108b8...907a`, `syft.exe` `9ac06a6f...268e52`, `vulnerability.db` `b1c93f49...ffafcdbd`) identical across ET-033 → ET-034 → ET-066 |
| `tasks/ET-037-release-readiness-evidence-consolidation-and-final-governance-review.md` | Flagged, and left open, "the database can become stale; future refreshes require the then-applicable authorization and governance process" | Verbatim match, ET-037 "Non-blocking limitations" section |
| `tasks/ET-066-packaging-time-dependency-offline-security-review-and-sbom-evidence-execution-record.md` / `tasks/IR-088-et-066-packaging-time-dependency-security-and-sbom-review.md` | Surfaced, in practice, the exact ambiguity this Strategy resolves | Confirmed — `grype db status -o json` raw output genuinely reports `"valid": false`, staleness-specific error, at ET-066 §5; ET-034's own precedent text ("A hash mismatch, invalid DB, non-offline execution, or unparseable result would have left both tasks Open/Blocked") verbatim-located and correctly applied as the basis for treating this as a Stop Condition |
| `spec/governance/requirement-change-process.md` (GOV-003) | "Raise an ADR if the change affects Architecture or a layer dependency; otherwise record the decision in the relevant specification revision" | Verbatim match, read in full |
| `adr/ADR-0012-windows-desktop-mvp-architecture.md` D5 | "A Windows 11 smoke test and an offline security/dependency scan of the new packaging-time dependencies must both be completed before release, regardless of signing status" | Verbatim match, line 43; Status field independently confirmed `Accepted` |
| `tasks/RCR-007-windows-desktop-mvp-authorization.md` | Origin of REQ-12216 | Verbatim match, line 44; Status field independently confirmed `Approved` |

No misquote, no stretched citation, no fabricated precedent found in any of the ten cited documents.

## 10. ET-066 Evidence Hash Independent Recomputation

IR-088 §7 explicitly disclosed a limitation: *"This review independently recomputed none of these hashes... a genuine limitation of a same-session review... An organization-independent review must re-hash all seven files from the committed... bytes directly."* This review closes that named gap. SHA-256 recomputed directly from the current working-tree bytes (re-run a second time within this review's own session, immediately before this document was written, to guard against drift between review and write):

```
e50b25fa8f7826e9087d062a24ea7d4dcec374c9a09adbdd6ce83bfdfbb4b272  packaging-time-dependencies.txt
4befc5c21df9a374562142b051e74382a07aa7c6638fdc76d77ca0653c2a5915  packaging-time-dependency-inventory.json
ba26761788f53fa8bb81d9e9b1030872138f1dab94b51ba1d623176bb8075dfe  tool-and-db-status.json
0a293853d644b68f22a09f22b7b219b4b3fee5595eb1128811319a30c87de888  provenance.json
891025868dc36cab61533fff79d72a92e34e8d0b70d3df06f45f10e398d30005  scan-summary.json
889c3ebf5178d367feeb8e9fb1c785233bcf8d3a2f56931a31178313457c5cde  execution.json
```

All six match `evidence/et-066/sha256.json` exactly, on both recomputation passes. Evidence-file integrity for ET-066 is now independently confirmed, not merely restated from the same-session record.

## 11. Fresh Validation

Re-run directly by this review, from the current working tree, before this document existed:

| Command | Result |
|---|---|
| `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider` | **557 passed, 7 skipped, 2 warnings** (both the pre-existing `jsonschema.RefResolver` deprecation notices from `tests/test_knowledge_repository_runtime.py:7`) |
| `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `git diff --check` | clean, exit 0 |

Matches ET-067 Execution Record §6 exactly. No deviation from the pre-existing baseline; ET-067 changed no source, test, or dependency file, so none was expected.

## 12. Release Readiness Boundary

v0.3.0 is **not** release-ready, unchanged by ET-066 or ET-067. REQ-12214 and REQ-12216 remain not implemented. RB-6 (offline security review) and RB-7 (SBOM) remain Standing. RB-10 remains Standing. `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md`, both unmodified in this range (§4), continue to record exactly this state as of GOV-019 (v1.21.0). ET-067 does not claim otherwise anywhere in its text — confirmed by direct read of §4.20 and §7 (Requirements Claim Boundary).

## 13. Findings

No blocking Defect found. No Stop Condition triggered.

- No architecture change (§5).
- No requirement created, altered, or overclaimed (§6).
- No traceability-matrix change (§7).
- No misrepresented precedent in the ten-document citation chain (§9).
- No hidden policy — the one substantive policy decision (§4.7's age-threshold adoption) is explicitly disclosed as a decision, not presented as pre-existing fact (§8).
- No completion-language violation — the prohibited phrases ("REQ-12216 implemented," "RB-6/7/10 discharged," "v0.3.0 release-ready," "security review completed," "scan completed," "SBOM produced") appear nowhere as claims in ET-067's Work Order or Execution Record.
- ET-066 evidence-file integrity, previously only same-session-asserted (IR-088 §7), is now independently confirmed by direct recomputation (§10).

**Residual item, disclosed and not a Defect:** the §4.6/§4.7 disclosed-judgment-call mechanism is reviewed and approved here as policy *text*. It has not yet been exercised by any real future ET (e.g., a resumed ET-066) to justify an actual reuse decision. This review certifies the mechanism as specified; it cannot and does not certify a track record of the mechanism in use, because none yet exists.

## 14. Decision

**ET-067 is APPROVED at organization-independent review tier**, with no Defect and no blocking Condition, no remediation required.

## 15. Remediation Determination

**No remediation required.**

## 16. What This Review Does Not Prove

- Does not prove REQ-12216 is implemented — it is not, and ET-067 does not claim it is.
- Does not prove RB-6, RB-7, or RB-10 is discharged — none is, and ET-067 does not claim any is.
- Does not prove v0.3.0 is release-ready — it is not, and no document in this Repository claims it is.
- Does not resume, close, or advance ET-066 — ET-066 remains **Stopped**, not Closed; this review does not decide whether ET-066's aged database should be reused or refreshed.
- Does not approve any specific database for reuse — it approves the *rule* (§4.6/§4.7) by which a future, separately authorized action would make that decision, not a specific instance of that decision.
- Does not constitute a security scan, SBOM generation, or vulnerability assessment of any kind — none was performed by this review, and none is claimed.
- Does not verify network-traffic absence independently (a limitation this Repository's own precedent — ET-032/033/034, IR-088 §5 — already discloses as shared and residual, not specific to this review).

## 17. Final Status

| Item | State |
|---|---|
| ET-067 | Approved as the governing Security Asset Lifecycle Strategy |
| IR-089 | Session-level only (superseded in ratification status, not in content, by this review) |
| IR-090 (this document) | Organization-independent |
| REQ-12216 | Not implemented — not advanced by ET-067 |
| RB-6, RB-7, RB-10 | Standing — not discharged by ET-067 |
| v0.3.0 release readiness | Not release-ready — unchanged |
| §4.6 stale-DB judgment-call mechanism | Approved as policy text; not yet exercised in a real resumed ET |
| ET-066 | Unchanged — remains Stopped, not Closed, not resumed by this review |
| Repository modification by this review | None — no file other than this one was created; no `spec/`, `adr/`, `desktop_app/`, `tests/`, `evidence/`, or `wheelhouse/` change |
