# IR-092 — Organization-Independent Review of ET-066-R1 (Resume Packaging-Time Dependency Offline Security Review and SBOM Evidence)

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-05 |
| Review type | Organization-Independent Governance Review of ET-066-R1 |
| Object under review | ET-066-R1 Execution Record, IR-091 (session-level, not independent), `evidence/et-066-r1/**`, commit `a9a3172657c61f81e50f46afa9c64c58a1bb128f` |
| Reviewer posture | Every substantive claim below was independently re-derived from primary sources (git objects, re-hashed files, re-executed tests, direct reading of committed JSON) in this review pass. ET-066-R1's own Execution Record and IR-091 are treated as claims to verify, not as authority. |
| Fresh-session discipline | This review does not treat ET-066-R1's own narrative, rationale, or self-assessment as established fact. Every figure below was independently recomputed against the actual repository state, not copied from the Execution Record's tables. |

## 1. Repository and Commit Baseline (independently re-derived)

| Check | Result |
|---|---|
| HEAD | `a9a3172657c61f81e50f46afa9c64c58a1bb128f` |
| Parent | `05dc4eb5c88b1685c99da5de4ed1e5b6f6b3c09b` (the IR-090 commit) — single parent, linear, no merge |
| `git status --short` | `?? wheelhouse/` only — pre-existing, unrelated |
| Commit `a9a3172` file set (`git show --stat`) | Exactly 12 files: `evidence/et-066-r1/{execution,packaging-time-dependencies.grype,packaging-time-dependencies.sbom,packaging-time-dependency-inventory,provenance,scan-summary,sha256,tool-and-db-status}.json`, `evidence/et-066-r1/{packaging-time-dependencies.txt,requirements.txt}`, `tasks/ET-066-R1-*-execution-record.md`, `tasks/IR-091-*.md` |
| Forbidden-path scan of commit | `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `adr/`, `tasks/RCR-*`, `wheelhouse/` — **none appear in the commit** |
| Catalog/Matrix/ADR/RCR-007/`evidence/et-066/` byte-diff, IR-090's commit → HEAD | **Empty** — zero drift, independently confirmed via `git diff --stat` |

**Verdict: matches ET-066-R1's own disclosed baseline. No divergence found.**

## 2. Independent Asset Identity Re-Verification

Re-hashed directly from the asset-store files, not read from any prior JSON record:

| Asset | Freshly computed SHA-256 | Matches ET-033/034/066/066-R1 chain |
|---|---|---|
| `grype.exe` | `752108b8dbf71be11dc5620e6d419caff1b4e71a0f92d9a7d35acabe725c907a` | Yes |
| `syft.exe` | `9ac06a6fa07f9d083ac2a8f96f06f54ab4a75840f2331b5d6077d9cf85268e52` | Yes |
| `vulnerability.db` | `b1c93f49f0bf15ed9c466e2197c22f7be95fba8b841d74e42d85867effafcdbd` | Yes |

**No hash mismatch, no corruption, no identity discrepancy — independently confirmed.**

## 3. Independent Evidence-File Re-Hash

All 9 non-self-referential files in `evidence/et-066-r1/` were independently re-hashed and compared against `sha256.json`'s recorded values. **All match exactly.** No post-commit drift, no CRLF-normalization corruption.

## 4. Independent SBOM / Scan Content Re-Verification

Read directly from the committed JSON, not from the Execution Record's summary table:

- `packaging-time-dependencies.sbom.json`: **7 artifacts**, exactly `altgraph 0.17.5`, `packaging 26.2`, `pefile 2024.8.26`, `pyinstaller 6.21.0`, `pyinstaller-hooks-contrib 2026.6`, `pywin32-ctypes 0.2.3`, `setuptools 83.0.0` — exact match to the 7-line manifest.
- `packaging-time-dependencies.grype.json`: `matches: []`; `descriptor.db.status.valid: true`; `descriptor.db.status.built: 2026-07-23T07:03:49Z`; scan target `evidence/et-066-r1/requirements.txt`.
- Manifest (`packaging-time-dependencies.txt`): exactly 7 lines, deterministic alphabetical order, unchanged from ET-066's own manifest (same SHA-256).

**Confirmed accurate. No overclaim, no underclaim.**

## 5. Independent Regression Re-Run

| Check | Result |
|---|---|
| `pytest -q` | 557 passed, 7 skipped, 0 failed |
| `pip check` | Clean |
| `git diff --check` | Exit 0, clean |

## 6. Completion-Language Scan (independent, full-text grep, not accepted from IR-091's claim)

Every prohibited phrase ("release-ready," "RB-6/7/10 discharged," "v0.3.0 secure," etc.) that appears anywhere in the committed files appears **only inside an explicit negation or a "prohibited claims not made" disclosure list** — never as an affirmative claim. **Confirmed clean.**

## 7. §4.6 Reuse Authorization — Substantive Re-Check

The Product Owner's decision text, reproduced in `tool-and-db-status.json`, correctly states the predicate facts this review independently reconfirms: identity intact (§2 above), only a calendar-staleness failure (re-confirmed: `grype db status` without override still returns `valid:false`, "built 1 week ago," per the pre-override raw output retained in the same file), and ET-067 §4.6 (organization-independently approved by IR-090, no Defect) as the applicable mechanism. The override value (`GRYPE_DB_MAX_ALLOWED_BUILT_AGE=336h0m0s`) is bounded and disclosed, not an unbounded disable (`GRYPE_DB_VALIDATE_AGE=false` was not used). **This is the first real exercise of §4.6, consistent with IR-090 §13/§16/§17's own statement that the mechanism was approved as policy text but not yet exercised — independently confirmed, not merely repeated from ET-066-R1's own framing.**

## 8. Special Determination — Chat Authorization vs. Physical Work Order

The requester asked this review to re-derive, independently of ET-066-R1's own justification, whether ET-066-R1's total absence of any `*-work-order.md` document is compliant with, or a deviation from, this Repository's own precedent. Re-derived below strictly from GOV-003, ET-062, IR-073, IR-075, ET-066, ET-067, IR-089, IR-090, and one additional primary source these citations point to (`spec/governance/review-package-standard.md`, GOV-006).

### 8.1 What IR-073's finding actually established

IR-073 §Governance Findings 1 (re-read in full, verbatim): *"GOV-013's Work Order Status row reads `Proposed — not authorized for execution`, and its Execution Record §2 discloses that this session's own execution instruction — not a repository-resident artifact — is the authorization source, identical in structure and honesty to the ET-054..ET-061 / GOV-008..GOV-012 pattern every prior document in this chain used."*

This finding is about **who/what authorizes the work** (a chat instruction, as opposed to a pre-existing RCR or ADR). It is not, and does not purport to be, a finding that a physical Work Order document may be omitted. On the contrary, the finding's own wording presupposes a Work Order document exists — it cites "GOV-013's Work Order Status row" as the very thing being checked for honesty.

### 8.2 What ET-062/IR-075 actually reaffirmed

ET-062's own Work Order (re-read in full) states its "Origin of scope" as "This session's own execution instruction" — **and still produces a complete, 20-section physical Work Order document** (`tasks/ET-062-...-work-order.md`), which IR-075 (organization-independent) explicitly names as one of the primary "Objects under review," independently re-derives every substantive claim from, and treats throughout as the authoritative scope boundary (e.g., IR-075 §on test-edit boundary: "within the Work Order's own... authorization (§9), independently re-read from the Work Order text itself"). **ET-062/IR-075 reaffirms exactly the same narrow point IR-073 made — a chat instruction can be the authorization source — while itself being direct, independent proof that this has never meant a Work Order document is optional.**

### 8.3 What ET-066 (ET-066-R1's own direct predecessor) actually did

ET-066 — the very task ET-066-R1 resumes — **has its own physical Work Order document** (`tasks/ET-066-...-work-order.md`, re-read in full for this review), which likewise states "Authorization | Product Owner, this session, explicit chat instruction" while still being a complete, 17-section formal document with its own Acceptance Criteria, Stop Conditions, Evidence Contract, and Authorized File Boundary. ET-067's Execution Record (§Sources re-read) and both IR-089 and IR-090 treat "ET-066 Work Order" as an existing, citable object throughout.

### 8.4 Whether ET-067 changes this precedent

ET-067's Execution Record (§4.1–§4.20, re-read for this review) defines the Security Asset Lifecycle Strategy's *technical and evidentiary* rules for asset reuse and refresh (§4.5–§4.13) and a consolidated Stop Condition list (§4.18). **Nowhere in ET-067, IR-089, or IR-090 is there any statement, express or implied, that a resumed/reuse-path ET may omit a Work Order document.** IR-090 §"GOV-003 process check" (re-read) explicitly treats ET-067 itself as "a documentation-only ET" that nonetheless required and received its own physical Work Order — reinforcing, not relaxing, the universal pattern. §4.20 describes "resuming ET-066" as "separate, future, evidence-bearing work, followed by its own GOV reconciliation" without qualifying its documentation form.

**Independent conclusion: ET-067 neither explicitly nor implicitly changes the Work Order precedent.**

### 8.5 Whether an explicit textual rule exists

`spec/governance/review-package-standard.md` (GOV-006, the one normative document found that specifies mandatory review-submission contents) mandates a "Completion Report," "Updated Documents," "Architecture Impact statement," etc. — it predates the ET-numbering convention and does not use the term "Work Order." **No single governance document was found that states, in so many words, "every ET must have a Work Order document."** GOV-003 (`spec/governance/requirement-change-process.md`) and the GOV-003-titled task file both refer to "a separate Work Order" as the standard authorization vehicle for an ET but do not state a Work Order is the only permitted form.

### 8.6 Determination

| Question | Independent answer |
|---|---|
| 1. Is Chat Authorization (session instruction as authorization *source*) permitted by precedent? | **Yes** — IR-073, reaffirmed by ET-062/IR-075, establishes this. |
| 2. Does ET-067 change that precedent? | **No** — explicitly or implicitly. ET-067 governs asset reuse/refresh mechanics, not documentation form, and its own execution (a "documentation-only ET") itself received a physical Work Order. |
| 3. Is the *total absence* of any ET-066-R1 Work Order document compliant, an Observation, a Minor Nonconformance, or a Defect? | **Minor Nonconformance.** No prior ET in this Repository's entire recorded history — including every case cited as precedent for chat-instruction authorization, and including ET-066 itself — has ever omitted the physical Work Order document, even when the Work Order's own text disclosed a chat instruction as its authorization source. There is no textual rule making a Work Order strictly mandatory, so this is not classified as a **Defect** (it does not corrupt or invalidate any substantive engineering claim — see §§1–7 above, all independently re-verified accurate). It exceeds a mere **Observation** because it is a structural deviation from an unbroken, cross-referenced, repository-wide pattern, not a documentation-hygiene nit. |

**Additional finding not asked for but material:** unlike the closest precedent for a disclosed procedural deviation (GOV-017/IR-080's Finding 1, the IR-079 commit-authorization deviation, which was self-disclosed *inside the committed governing document itself* "before any external reviewer raised it"), **ET-066-R1's own committed Execution Record does not mention the absence of a Work Order anywhere.** The deviation was disclosed to the Product Owner in the conversation that produced ET-066-R1, but that disclosure was not carried into the committed artifact. This review treats this as part of the same Minor Nonconformance, not a separate, more serious finding, because (a) the Product Owner did receive the disclosure and made an informed decision to proceed to Phase A commit regardless, and (b) this IR-092 record now closes that gap by making the finding part of the permanent repository record.

### 8.7 Finding Record

| Attribute | Determination |
|---|---|
| Classification | **Minor Nonconformance** |
| Disclosure | **Partially disclosed** — surfaced to the Product Owner in-session before the Phase A commit; **not** carried into the committed ET-066-R1 Execution Record text itself. |
| Content impact | **Content-neutral** — does not affect the correctness of the SBOM, scan results, hash verification, or any Acceptance Criterion (§§1–7 above independently confirm all engineering evidence is accurate). |
| Scope of effect | Documentation-completeness only; no code, evidence, or requirement-status impact. |
| Effect on ET-066-R1's engineering evidence validity | **None.** The evidence stands independent of whether a Work Order document exists. |
| Blocking status | **Non-blocking.** |
| Remediation | **Recommended, not required**: either (a) a lightweight retroactive `ET-066-R1-*-work-order.md` restoring the unbroken pattern, or (b) explicit ratification of this specific omission in a future governance record (mirroring GOV-017's ratification of the IR-079 commit deviation), so it is not read as a license for future ETs to omit Work Orders without disclosure. |
| Precedential status | **Explicitly not a general precedent.** This finding must not be read as establishing that future ETs may omit a Work Order when authorized by chat instruction. The unbroken pattern (§§8.1–8.3) remains the Repository's actual practice. |

## 9. Release-Readiness Boundary

**Explicit overall claim boundary**: this review finds **no engineering Defect** and **no blocking Condition** anywhere in ET-066-R1's evidence, execution, or claims — the sole finding raised (§8.7) is a non-blocking Minor Nonconformance, not a Defect and not a Condition. **REQ-12216 is not yet governance-reconciled** by this review or by ET-066-R1 itself; advancing its Catalog/Matrix status remains a separate, future GOV reconciliation action, not performed here.

This review, like IR-088 and IR-091 before it, **does not discharge, close, or advance** RB-6, RB-7, or RB-10, and makes no release-readiness declaration. `v0.3.0` remains explicitly not release-ready.

## 10. What This Review Does Not Prove

Does not perform GOV reconciliation (explicitly out of scope, per instruction). Does not ratify the Minor Nonconformance in §8.7 — ratification, if pursued, is a future governance action. Does not certify that a Work Order is strictly required by written rule (no such rule was found) — only that its absence deviates from an unbroken, cross-referenced, 100%-consistent prior practice. Does not re-examine `evidence/et-066/` (ET-066's own record), which was independently confirmed byte-unchanged (§1) but not re-audited on its own merits — that was already done by IR-088.

## 11. Final Review Decision

```
IR-092 Decision: Approved with Observation
```

**Basis.** Every substantive engineering claim in ET-066-R1 — asset identity, the §4.6 reuse authorization and its bounded override, the manifest-filename remediation and its disclosed rationale, the SBOM and scan results, the regression figures, and the Authorized File Boundary — was independently re-derived in this review from primary sources and found accurate, with no overclaim, no underclaim, and no evidence gap. The one finding (§8.7, Minor Nonconformance: no ET-066-R1 Work Order document exists, and its absence is not disclosed within the committed Execution Record) is non-blocking, content-neutral, and does not disturb this Approval, but is recommended for remediation or explicit ratification in a future cycle.

## Traceability

IR-092 (this review — organization-independent); ET-066-R1 (Execution Record, `evidence/et-066-r1/**`, both treated as objects under review, unmodified by this review), commit `a9a3172657c61f81e50f46afa9c64c58a1bb128f`; IR-091 (session-level supporting review, not organization-independent, unmodified, sealed); ET-066 (Work Order, Execution Record, Stopped/not Closed, unmodified, `evidence/et-066/` byte-unchanged); IR-088 (session-level, unmodified); ET-067 (Work Order, Execution Record, unmodified); IR-089 (session-level, unmodified); IR-090 (organization-independent, `05dc4eb5`, unmodified — the review that ratified §4.6/§4.7 as policy text); ET-062 (Work Order, Execution Record, unmodified, cited as Work Order precedent); IR-073 (organization-independent, unmodified, cited for the chat-authorization finding); IR-075 (organization-independent, unmodified, cited as Work Order precedent); GOV-003 / `spec/governance/requirement-change-process.md` (unmodified); `spec/governance/review-package-standard.md` (GOV-006, unmodified); ADR-0012, RCR-007 (unmodified); Requirements Catalog and Traceability Matrix (independently confirmed byte-unchanged throughout, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`); GOV reconciliation for ET-066-R1 (**not started, not scoped, not derived by this review**, per instruction).
