# IR-136 — Organization-Independent Review of ET-079 Post-RR-004 Release Sequencing Reconstruction

| Field | Value |
|---|---|
| Document ID | IR-136 |
| Reviews | ET-079 Work Order, Execution Record, and IR-135's stated session-level boundary |
| Review type | **Organization-independent review** |
| Date | 2026-08-11 |
| Decision | **Approved with Observation** |

## 1. Organization-Independence Gate

| Question | Answer |
|---|---|
| Did this reviewer author or participate in the ET-079 Work Order? | No. |
| Did this reviewer author or participate in the ET-079 Execution Record? | No. |
| Did this reviewer author or participate in IR-135? | No. |
| Did this reviewer perform ET-079's sequencing analysis? | No. |
| Did this reviewer participate in RR-004 / IR-134 or ET-077 / IR-131 execution or review? | No. |
| Does this reviewer have continuity with an earlier ET-079 transcript? | No. |
| Is any other authorship, execution, or continuity conflict known? | No. |

**Gate result: Passed.** This review reconstructs its conclusions from committed Git objects, current repository records, and fresh read-only checks. IR-135 is correctly limited to a session-level review and is not used as a substitute for this independent review.

## 2. Repository Baseline and Git Integrity

| Check | Observed value |
|---|---|
| Repository root / branch | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` / `main` |
| HEAD | `087e9ff389a7e6b612c9667d62f8f3b019fb0d38` |
| HEAD subject / parent | `docs(et-079): reconstruct post-rr-004 release sequencing` / `8b3c983edd2420542b14c56c6760bdf3aba9b082` |
| `origin/main` / ahead-behind | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` / 93 ahead, 0 behind |
| Worktrees | One: this repository on `main` |
| Local and remote tags | `v0.1.0`, `v0.2.0` only |
| `v0.3.0` tag | Absent locally and remotely |
| Worktree status | No staged or unstaged tracked change; `wheelhouse/` is the sole pre-existing untracked directory |
| Integrity checks | `git diff --check`, cached equivalent, and `git fsck --no-dangling --no-reflogs` clean |

ET-079 is the current HEAD, is on `main` ancestry, and its commit adds exactly its Work Order, Execution Record, and IR-135. No later commit exists that could supersede its sequencing evidence. No release commit, tag, push, GitHub Release, checksum publication, or external publication is present.

Fresh read-only checks found `pip check` successful and an unfiltered root-level pytest collection of **572 tests**. They do not replace the distinct full-suite execution evidence discussed below.

## 3. RR-004 and Historical Test-Evidence Reconstruction

ET-077 / IR-131 remains credible historical, independently reviewed evidence: with a repository-external controlled `--basetemp`, the full root suite completed **565 passed, 7 skipped, 2 warnings**, exit code 0, and `pip check` passed. IR-131 also established that the command was unfiltered and used no hidden selection or exclusion.

RR-004's own attempted fresh full suite reached test progress but ended during pytest temporary-directory cleanup with `PermissionError: [WinError 5] Access is denied` while scanning the chosen external base directory. It records no assertion failure and therefore did **not** form a RR-004 fresh PASS. IR-134 independently corroborates that distinction and retains RR-004's **Not Ready** Gate Decision.

ET-077/IR-131's source-root false-positive reconstruction explains why a repository-external temporary location is required: placing simulated frozen paths under the source tree can make the source-root containment assertions fail by construction. The record supports an environment reproducibility / temporary-directory cleanup reliability observation, not a production defect. No product-defect evidence was found; the stop condition is not triggered.

## 4. Controlling Gate and Dependency Reconstruction

`spec/governance/release-readiness-checklist.md` remains the controlling reusable gate; no later authority supersedes it. It applies Sections A–H as applicable, requires **Not Ready** for any incomplete, unsupported, inconsistent, or blocked applicable item, and makes clear that the checklist does not itself authorize a release.

The current controlling states are preserved:

| Item | State and dependency direction |
|---|---|
| RB-4 | Standing; the published-checksum / publication-facing condition remains unmet. |
| RB-10 | Standing; REQ-12214 remains its sole constituent. |
| RB-11 | Standing; no explicit release authorization, tag, push, or publication exists. |
| RB-9 | Standing aggregate Release Gate; it assesses the supported gate result and is not a separately remediable publication prerequisite. |
| REQ-12214 | `implemented (engineering-complete), release-unverified`; RCR-007 requires the v0.3.0 binary/zip to be accompanied by a **published** SHA-256 checksum. |

`evidence/et-074/checksum-provenance.json` is local engineering evidence, not publication evidence. Likewise, the standalone unsigned/SmartScreen disclosure and release-notes draft are not formal published v0.3.0 Release Notes or a Release Declaration. These facts do not satisfy applicable ADR-0012 D12 publication-facing conditions.

## 5. Sequencing Review

**Controlled fresh-validation predecessor: Confirmed with Qualification.** RR-004 / IR-134's cleanup observation remains unclosed and materially prevents a new current full-suite PASS from being reproducibly relied on in a later readiness record. A separately authorized repository-external `--basetemp` cycle can validate create/read/write/remove and pytest cleanup without changing product code, tests, ACLs, release state, or publication. No more prior prerequisite was found.

The qualification is that the checklist does not automatically authorize any successor merely by listing its gate items. ET-079 correctly recommends, but does not authorize, this order:

1. Controlled fresh-validation / temporary-directory reproducibility.
2. Separately authorized release-preparation planning for version, formal release documents, commit/artifact binding, and a lawful publication-evidence path.
3. A new append-only readiness re-evaluation that may still return `Not Ready`.
4. Only after a supported positive gate, distinct release-authorization governance; only then may explicitly authorized tag, push, or publication be considered.

The order is compatible with A–H and D12. No phase can be skipped, no missing phase or circular dependency was found, and it does not confuse evaluation with authorization or authorization with publication. Phase 2 remains planning scope, not execution scope.

## 6. Historical Boundaries, Observations, and Scope

RR-002, RR-003, and RR-004 remain separate historical snapshots. ET-079 does not modify, reinterpret as Ready, or overwrite any of them; a later assessment must be a new append-only RR.

The ET-073 / ET-074 Catalog/Matrix citation gap remains the previously classified informational, non-blocking observation. It does not require repair before Phase 1, does not create a recursive GOV obligation, and should instead be re-disclosed and assessed in the next applicable readiness or governance record.

ET-079 makes no execution authorization. Its committed scope has no product or test change, ACL change, version change, release-document creation, artifact build, blocker discharge, REQ-12214 promotion, tag, push, GitHub Release, checksum publication, external publication, or `Approved for Release` decision. No scope creep or sequencing overclaim was found.

## 7. Findings

| ID | Severity | Finding | Required remediation |
|---|---|---|---|
| O-1 | Observation | RR-004 current fresh-suite evidence remains incomplete because pytest cleanup is not yet reproducibly demonstrated in the applicable environment. | In a separately authorized future Work Order, perform the bounded external-`--basetemp` reproducibility cycle before relying on a new current full-suite PASS. |
| O-2 | Observation | ET-073 / ET-074 evidence supersession remains uncited in the Catalog/Matrix. | Re-disclose and evaluate it in a properly scoped future readiness/governance record; do not manufacture a recursive closure cycle. |

No Blocking, Major, or Minor finding was identified in ET-079. No blocking remediation is authorized or performed by this review.

## 8. Final Decision

```
ET-079: Approved with Observation — organization-independent review complete.
```

1. The sequencing reconstruction is credible.
2. Controlled fresh validation is the next proper predecessor, with the stated authorization qualification.
3. The environment issue is correctly classified; no production defect evidence exists.
4. Phase 1 → Phase 2 → Phase 3 → Phase 4 is correct.
5. The Release Readiness Checklist remains controlling.
6. RB-4, RB-9, RB-10, RB-11, and REQ-12214 retain their stated statuses.
7. Version/release-document/commit binding is correctly future release-preparation planning, and D12 local evidence is not publication evidence.
8. Historical boundaries, the non-blocking citation observation, and minimal non-recursive governance are preserved.
9. No blocking remediation is required for ET-079 itself.

ET-079's sequencing recommendation may now formally be treated as **organization-independently validated**. A new, separately authorized controlled fresh-validation / temporary-directory reproducibility Work Order may be created; this review neither creates nor starts it.

## 9. Explicit Non-Actions

- No production code, test, ACL, blocker, requirement, version, release file, RR, Catalog, Matrix, ADR, or RCR was modified.
- REQ-12214 was not promoted and no blocker was discharged.
- No release commit, artifact build, push, tag, GitHub Release, checksum publication, external publication, or publication authorization occurred.
- `wheelhouse/` was not added or modified.

## Traceability

ET-079 Work Order and Execution Record; IR-135; RR-004; IR-134; ET-077; IR-131; RR-003; IR-129; RR-002; IR-127; ADR-0012 D12; RCR-007 REQ-12214; `spec/governance/release-readiness-checklist.md`; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `evidence/et-074/checksum-provenance.json`; `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`.
