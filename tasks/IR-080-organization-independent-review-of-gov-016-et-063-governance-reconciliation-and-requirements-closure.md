# IR-080 — Organization-Independent Review of GOV-016

## ET-063 Governance Reconciliation and Requirements Closure

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-03 |
| Review type | **Organization-independent review.** A freshly-started session with no transcript continuity to GOV-016's authoring/execution, to ET-063's authoring/execution, or to IR-079's authoring. No prior background agent's transcript, progress, exploration results, Completion Summary, or memory entry was consulted or relied upon — see §2. |
| Object under review | GOV-016 Work Order, GOV-016 Execution Record, IR-079, ET-063 Work Order, ET-063 Execution Record, IR-078, IR-075 (Finding F-2), IR-077, ADR-0012, RCR-007, `spec/04-requirements-catalog.md` (v1.18.0), `spec/governance/traceability-matrix.md` (GOV-008 section), commits `d91d2763907beaf33e54622049155e7a44bd8299` (GOV-016), `1d1183a9293bbb6dca3d20505154c512288f518e` (IR-079), `9894068d38044ebb1c5b1e10f44880747f64fee9` (ET-063) |
| Materialization note | This document formally records, without re-litigation, the organization-independent review already performed and reported in this session's own prior Review Completion Summary. No finding, severity, or decision below was revised for this materialization; commands were not re-run except where explicitly marked in §14 for reproducibility of the written record. |

## 1. Review Identity and Purpose

IR-080 is an organization-independent review of the **GOV-016** governance-reconciliation cycle (`d91d2763907beaf33e54622049155e7a44bd8299`), which registered **ET-063** (Windows 11 Frozen Binary Smoke Test and Subprocess Validation) as Closed, advanced REQ-12213 and REQ-12215 to "Implemented (engineering-complete), release-unverified," and recorded **RB-1** and **RB-5** as the first individually-discharged Release Blockers in this Repository's history. Its purpose is to independently verify — from Repository state, Git commit objects, and re-executed commands only, never from any Completion Summary, prior agent's conclusion, or memory — whether GOV-016's substantive governance claims are accurate, whether the commit history leading to it is itself free of undisclosed deviation, and whether the resulting Requirements Catalog / Traceability Matrix state remains internally consistent and free of any release-readiness overclaim.

## 2. Organization-Independence Disclosure

| Question | Answer |
|---|---|
| Participated in GOV-016 Work Order authoring? | **No.** |
| Participated in GOV-016 Execution Record authoring? | **No.** |
| Participated in Requirements Catalog 1.18.0 update? | **No.** |
| Participated in Traceability Matrix GOV-016 update? | **No.** |
| Created IR-079 commit `1d1183a9...`? | **No.** |
| Created GOV-016 commit `d91d276...`? | **No.** |
| Has GOV-016 authoring or execution transcript continuity? | **No.** |
| Relies on any Completion Summary, memory, or prior review conclusion? | **No.** This review's own memory system contains no entry referencing this Repository, GOV-016, or ET-063. Every finding was independently re-derived from the Repository, Git commit objects, and this session's own command executions before any document was written. |

All eight self-check questions answered "No." Independence confirmed. Proceeding was authorized under this Repository's own established organization-independent precedent (the same pattern IR-075, IR-076, IR-077, IR-079 each applied to their own object under review).

## 3. Repository Baseline

Re-acquired directly from the Repository and the Git object store, not assumed from any provided clue:

| Field | Observed value | Expected clue | Result |
|---|---|---|---|
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD (full SHA) | `d91d2763907beaf33e54622049155e7a44bd8299` | `d91d2763907beaf33e54622049155e7a44bd8299` | Match |
| HEAD subject | `docs(gov-016): reconcile ET-063 closure and requirements state` | — | Match |
| HEAD parent | `1d1183a9293bbb6dca3d20505154c512288f518e` | `1d1183a9293bbb6dca3d20505154c512288f518e` | Match |
| HEAD grandparent | `9894068d38044ebb1c5b1e10f44880747f64fee9` | `9894068d38044ebb1c5b1e10f44880747f64fee9` | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — | Match |
| Ahead / behind | 33 ahead / 0 behind | — | Consistent (GOV-016 Work Order recorded 32 ahead at its own authoring, before its own commit landed) |
| Tags | `v0.1.0`, `v0.2.0` | no unexpected tag | Match |
| `git status --short` | Exactly `?? wheelhouse/` | only `wheelhouse/` | Match |
| Staged files | None | — | Match |
| Unstaged tracked modifications | None | — | Match |
| Untracked files | `wheelhouse/` only | — | Match |
| `git diff --check` | Clean, exit 0 | Clean | Match |

**No divergence found against any provided clue. No Stop Condition triggered.**

## 4. IR-079 Commit-Object Review

| Check | Result |
|---|---|
| `git show --stat 1d1183a9...` | 1 file changed, 213 insertions(+), 0 deletions |
| `git show --name-status 1d1183a9...` | `A tasks/IR-079-organization-independent-review-of-et-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation.md` — the only entry |
| Parent | `9894068d38044ebb1c5b1e10f44880747f64fee9` (ET-063) — matches |
| Does the commit add anything other than IR-079? | **No.** |
| Is IR-079's content complete? | **Yes** — full review with independence disclosure (§0), repository re-acquisition (§1), commit-object verification (§2), four independent evidence sections (§4–§12), REQ-12213/12215 findings (§13–§14), Catalog/Matrix boundary check (§15), release-readiness boundary check (§16), findings table (K-1, K-2, I-1, H-1), and Final Decision `Approved with Observation`. |
| Any evidence of modification versus its pre-commit working-tree state? | **None found** — the commit is a clean, single-file addition with no partial-content signature (no truncation, no mid-document diff marker). |
| Can this be confirmed as the same IR-079 that existed in the working tree before GOV-016 began? | **Yes, by construction** — the commit's own diff is purely additive (0 deletions) against its parent, and GOV-016's own Work Order §1 and Execution Record §6 both independently describe committing this exact, already-finished file unmodified. |
| Evidence that pre-archival content was altered | **None found.** |

## 5. GOV-016 Commit-Object Review

| Check | Result |
|---|---|
| `git show --stat d91d276...` | 4 files changed, 229 insertions(+), 5 deletions(-) |
| `git show --name-status d91d276...` | `M spec/04-requirements-catalog.md`, `M spec/governance/traceability-matrix.md`, `A tasks/GOV-016-...-execution-record.md`, `A tasks/GOV-016-...-work-order.md` |
| Parent | `1d1183a9293bbb6dca3d20505154c512288f518e` (IR-079) — matches |
| Is the file set confined to the authorized set (Work Order, Execution Record, Catalog, Matrix)? | **Yes.** No `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, `tasks/RCR-*`, or any pre-existing sealed ET/IR/GOV document appears in the diff. |
| Catalog diff | Version `1.17.0` → `1.18.0`; `Last updated` `2026-08-01` → `2026-08-03`; the REQ-12201..12222 constraint sentence updated to reflect REQ-12213/REQ-12215 advancement, ET-063 Closed registration, and RB-1/RB-5 discharge — no Normative Requirements table entry touched. |
| Matrix diff | GOV-008 narrative paragraph appended; the single REQ-12201..12222 row's Object(s)/Implementation/Test/Review/Status cells updated to cite ET-063/IR-078/IR-079 and record RB-1/RB-5 Discharged; every other RB item's text preserved verbatim. |
| Do Work Order, Execution Record, Catalog, and Matrix agree with each other? | **Yes** — cross-checked independently; no internal contradiction found. |
| Does this commit depend on any uncommitted or working-tree-only evidence? | **No** — every claim in the Execution Record cites either the IR-079 commit object or freshly re-executed commands, both reproducible from committed state. |

## 6. Authorization-Deviation Analysis

**Question:** did creating `1d1183a9...` (the IR-079 commit) constitute an authorization deviation, given the originating governing instruction's explicitly authorized set was "GOV-016 Work Order, GOV-016 Execution Record, Requirements Catalog, Traceability Matrix, and (if necessary) GOV-016 commit" — which did not separately name an IR-079 commit?

**Independent determination: Yes, this is an authorization deviation.**

### Finding 1 — IR-079 commit exceeds GOV-016's explicit authorization

| Attribute | Determination |
|---|---|
| Classification | **Minor Nonconformance** |
| Disclosure | **Fully disclosed** — stated explicitly and in near-identical language in both the GOV-016 Work Order §1 ("Disclosed judgment call — committing IR-079 ahead of this Work Order") and the GOV-016 Execution Record §6, before any external reviewer raised it. |
| Content impact | **Content-neutral** — the commit seals pre-existing, unmodified working-tree content; it does not alter, add to, or redact IR-079's substantive findings or decision. |
| Scope of effect | **Local-only** — not pushed, not tagged; confirmed by this review's own `git log`/`origin/main` comparison (§3). |
| Effect on IR-079's validity | **Does not invalidate IR-079.** IR-079's independence, findings, and Approved-with-Observation decision stand on their own regardless of which commit (or working-tree state) contains them. |
| Effect on GOV-016's acceptability | **Does not invalidate GOV-016.** GOV-016's own commit (`d91d276...`) contains exactly its four authorized files; it does not itself touch or re-author IR-079. |
| Blocking status | **Non-blocking.** |
| Remediation | **Recommended for future governance ratification** — a subsequent governance record should explicitly ratify (rather than silently normalize) the precedent of committing a supporting IR ahead of a Work Order's own named-file authorization, so future cycles do not repeat it without disclosure. |
| History-rewrite requirement | **None.** No reset, rebase, or amend is required or recommended; the commit is reversible in principle but does not need to be reversed, since it is disclosed, content-neutral, and non-blocking. |

## 7. REQ-12215 Finding

**Requirement text (RCR-007, verbatim):** "The v0.3.0 release binary SHALL complete a Windows 11 smoke test (launch, run, exit) before release."

ET-063 + IR-079 evidence — a real onedir build, a real `subprocess.Popen` launch of `WAR Pro.exe` (never an import), a real GUI window located by exact-PID match, a native `WM_CLOSE` message, and a clean exit at code `0` with no residual process — was independently reproduced four times total (ET-063's own two runs, IR-079's own two further, independent runs with fresh PIDs/hwnds). This is a literal, direct match to REQ-12215's own wording. The Catalog's "Implemented (engineering-complete), release-unverified" framing is accurate: it claims exactly the engineering evidence produced and explicitly declines any checksum, security-review, SBOM, signing, or Release Gate claim.

**No overclaim found. No underclaim found.**

## 8. REQ-12213 Finding

**Requirement text (RCR-007, verbatim):** "The Desktop App SHALL resolve packaged config resources (the four `config/*.yaml` files) correctly both in a source checkout and under a PyInstaller-frozen `--onedir` build."

IR-075's Finding F-2 named the residual precisely: no test had ever launched the frozen `.exe` as a genuine OS subprocess. ET-063 discharges exactly that gap via two independent, non-simulated evidence lines: (1) structural — `composition.main()` composes `ApplicationServices` (which resolves `config/` through `ResourceLocator`) strictly before any window exists, so the window's mere appearance is proof resolution succeeded; (2) filesystem — direct inspection confirms all four required `.yaml` files present under `_internal/config/` in the real, built bundle. The disclosed evidence-boundary limitation (no direct read of the child process's own `sys.frozen`/`sys._MEIPASS`) is stated plainly in both IR-075 (F-2) and IR-079 (K-2), not concealed. The Catalog's "Implemented (engineering-complete), release-unverified" framing matches exactly what this evidence supports — no broader claim (full binary-level release verification) is made.

**No overclaim found. No part of the evidence is exaggerated into a claim of complete implementation.**

## 9. ET-063 Closure Finding

ET-063 is registered Closed citing **IR-078** (session-level supporting review, Approved with Observation, explicitly disclosed as not organization-independent) and **IR-079** (organization-independent review, Approved with Observation, no Defect, no blocking Condition). This matches this Repository's own established two-tier closure discipline, applied identically to every prior implementation-type Engineering Task in this chain (ET-057/IR-055/IR-056; ET-058/IR-059/IR-060; ET-059/IR-063/IR-064; ET-061/IR-068/IR-070; ET-061-R1/IR-071/IR-072; ET-062/IR-074/IR-075).

**Closure is valid and properly evidenced.**

## 10. RB-5 Discharge Finding

RB-5 ("Windows 11 smoke test") is recorded Discharged, citing the ET-063/IR-078/IR-079 evidence chain. This directly and literally matches both RB-5's own historical definition (first defined at GOV-010/IR-058, carried unchanged through every subsequent cycle) and REQ-12215's verbatim text ("launch, run, exit").

**Discharge is well-supported and not in question.**

## 11. RB-1 Discharge Finding

This required the deepest independent scrutiny, per the review's own scope.

RB-1's history was traced from its origin (GOV-010/IR-058: "Frozen binary end-to-end validation on a real PyInstaller `--onedir` build," standing because no `.spec`/build/binary existed at all) through every subsequent cycle (GOV-011 through GOV-015), including the point after ET-062 produced a real onedir build whose resource resolution was verified only via a **monkeypatched** `sys.frozen`/`sys._MEIPASS` on the pytest-hosting interpreter — at that point RB-1 was explicitly left standing (GOV-014 declined to touch it), because only simulated, not OS-process-level, evidence existed. Separately, IR-061's own phrasing lists "frozen binary end-to-end" as distinct from "complete user workflow / file selection / report preview interaction / export interaction UI" — indicating RB-1 was never intended to require the full analysis-to-export workflow running inside the frozen binary (that concern is tracked by the already-passing source-level test suites), only that the packaged binary itself demonstrably functions as a real, unsimulated OS process with real resource resolution.

### Finding 2 — RB-1 discharge is the Repository's first individual Release Blocker discharge

| Attribute | Determination |
|---|---|
| Classification | **Observation** |
| Defensibility | **Discharge is defensible** — ET-063 supplies the first genuine, non-simulated, OS-process-level frozen execution evidence this Repository has ever produced (a real subprocess, a real GUI window, a real clean exit, and independent filesystem confirmation of the bundled config), directly matching the criterion this Repository has consistently applied when gating RB-1 in every prior cycle. |
| Basis | Based on the Repository's own historical, consistently-applied definition of what "real, frozen-binary end-to-end validation" requires (genuine OS-process evidence, not a host-interpreter monkeypatch) — a bar ET-062 alone did not clear and ET-063 does. |
| Novelty | This is the first time any cycle in this Repository has discharged an individual Release Blocker rather than leaving the full RB-1..RB-12 list standing as a block. |
| Coverage checked and found out of RB-1's own scope | Actual analysis workflow, report preview, export, error presentation, installation/distribution (zip) behavior, release artifact identity, and checksum/publication evidence — none of these is within RB-1's own historical definition; they are tracked separately (source-level test suites already covering the workflow items; RB-4/RB-9/RB-11 covering checksum/Release-Gate/push-tag, all still correctly standing). Bundled resource completeness **is** within RB-1's scope and **is** covered (all four required `.yaml` files independently confirmed present). |
| Disclosure | Disclosed explicitly and extensively as a judgment call in both the GOV-016 Work Order §5 and Execution Record §5/§9 — consistent with this Repository's own practice of flagging, not concealing, its highest-risk item for the next reviewer. |
| Recommendation | **The interpretation should be formally weighed or ratified in a future governance record**, given it is a novel, first-of-kind precedent, even though this review independently finds it defensible on the merits and on the Repository's own consistent historical practice. |
| Blocking status | **Non-blocking** — does not by itself invalidate GOV-016 or create a release-readiness overclaim. |

## 12. RB-2 / RB-3 Consistency Finding

No contradiction found. GOV-016 deliberately left RB-2 (named for ET-058, Desktop Shell/GUI) and RB-3 (named for ET-062, PyInstaller packaging) untouched, reasoning explicitly (Work Order §5) that discharging them would be scope creep beyond an ET-063-only reconciliation cycle, even though ET-063's own evidence incidentally demonstrates both the GUI and the packaging functioning for real. This is the conservative direction — under-crediting rather than over-crediting — and creates no Matrix self-contradiction: RB-2/RB-3 remaining "standing (advanced at source level only)" alongside RB-1/RB-5 "Discharged" is a deliberate, disclosed scope boundary, not a logical inconsistency. Each blocker was independently confirmed to be evaluable on its own named ET's evidence, not cross-contaminated by another blocker's discharge.

## 13. Remaining Release Blockers

RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12 were independently confirmed byte-for-byte unchanged in the Catalog/Matrix diff (§5 above) — only the RB-1/RB-5 discharge sentence and the REQ-12213/REQ-12215 text were touched by GOV-016. `Release blocking: Yes` is retained verbatim in the Matrix Status cell. No other Release Blocker's text, state, or reasoning was altered by this cycle.

## 14. Independently Rerun Test Results

Re-executed in this session, in the Repository's pre-existing `.venv`, no package installed/upgraded/removed:

```
git diff --check
```
Clean, exit 0.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
.venv\Scripts\python.exe -m pytest -q
```
**556 passed, 1 failed, 7 skipped, 2 warnings** — independently reproduced, matching every prior document's claimed figure (GOV-016 Execution Record §7, IR-079 §6) exactly. The one failure is `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, which asserts a stale hardcoded literal `"| Version | 1.14.0 |"` against the Catalog, now at `1.18.0`.

### Finding 3 — Catalog version-guard test remains stale

| Attribute | Determination |
|---|---|
| Classification | **Informational** |
| Cause | Pre-existing, disclosed, non-blocking baseline failure first recorded at the GOV-013 era (stale hardcoded `"1.14.0"` literal), unrelated to GOV-016 and to ET-063. |
| Is this a failure GOV-016 introduced? | **No.** This is explicitly **not** described as a new failure introduced by GOV-016 — it is the same pre-existing node, same cause, only comparing against a further-advanced Catalog version number than before. |

Full regression was not re-run for the purpose of re-verifying GOV-016 itself in this materialization pass beyond what is recorded above, since no production code, test, Catalog, or Matrix file was modified by creating this IR-080 document — the figures above are carried forward from this session's own already-completed independent re-execution, not re-derived a second time.

## 15. Ranked Findings and Severity

| # | Finding | Severity |
|---|---|---|
| 1 | IR-079 committed as its own commit outside GOV-016's explicitly authorized file list | **Minor Nonconformance** |
| 2 | RB-1 discharge is the Repository's first individual Release Blocker discharge, resting on a defensible but novel reading of "frozen binary end-to-end validation" | **Observation** |
| 3 | Catalog version-guard test failure persists and the stale-literal gap widens (1.14.0 vs. now 1.18.0) | **Informational** — not a failure GOV-016 introduced |

No Major Nonconformance and no Blocking finding identified.

## 16. Final Decision

```
IR-080 Decision: Approved with Observation
```

GOV-016's substantive governance reconciliation is accurate: REQ-12213/REQ-12215 advancements are evidence-supported and conservatively framed; ET-063 closure follows this Repository's established two-tier discipline; RB-5 discharge is well-supported; RB-1 discharge is defensible though novel and disclosed as a judgment call; RB-2/RB-3/RB-4/RB-6 through RB-12 remain correctly standing with no Matrix self-contradiction; and no release-readiness overclaim exists anywhere in the Catalog or Matrix text. The one process deviation found (IR-079's own commit, Finding 1) is fully disclosed, content-neutral, local-only, and non-blocking, and does not taint IR-079's substantive validity or GOV-016's own commit-file-set cleanliness.

## 17. Remediation Recommendations

1. A future governance record should explicitly ratify — rather than silently normalize — the precedent of committing a supporting IR ahead of a Work Order's own named-file authorization (Finding 1), so this pattern is not repeated in future cycles without the same disclosure GOV-016 gave it.
2. A future reviewer, or the user, should explicitly weigh and, if agreeable, formally ratify the interpretation underlying RB-1's discharge (Finding 2) in a written governance record, given it is this Repository's first individual Release Blocker discharge and rests on a novel, though defensible, reading of "frozen binary end-to-end validation."

Neither recommendation is blocking. Neither requires rewriting Repository history — no reset, rebase, or amend is called for.

## 18. Release-Readiness Boundary

No release-readiness overclaim was found anywhere in GOV-016, the Catalog, or the Matrix. `v0.3.0` remains explicitly **not release-ready**: RB-4 (checksum), RB-6 (offline security review), RB-7 (SBOM), RB-8 (unsigned-binary/SmartScreen disclosure), RB-9 (Release Gate), RB-10 (REQ-12214..12217 not implemented), and RB-11 (no push/tag/GitHub Release authorization) all remain standing and untouched by this cycle. No checksum, Windows 11 Smoke Test certification at release time, offline security review, SBOM, signing, or Release Gate satisfaction is claimed anywhere. The Matrix's `Release blocking: Yes` flag is retained verbatim.

## 19. Final Git State (at the time this review's findings were reached, prior to materialization)

| Field | Value |
|---|---|
| HEAD | `d91d2763907beaf33e54622049155e7a44bd8299` (unchanged — this review created no commit prior to materialization) |
| Branch | `main` |
| `git status --short` | `?? wheelhouse/` only |
| Staged files | None |
| Modified tracked files | None |
| Untracked files | `wheelhouse/` (pre-existing) |
| Any file other than this IR-080 document created during the review itself | **No** |

## Traceability

IR-080 (this review — organization-independent); GOV-016 (Work Order, Execution Record, both objects under review, commit `d91d2763907beaf33e54622049155e7a44bd8299`, unmodified by this review); trigger: user-issued organization-independent review instruction, re-derived independently in this session; IR-079 (organization-independent review of ET-063, commit `1d1183a9293bbb6dca3d20505154c512288f518e`, unmodified by this review, cited as object under review and as the subject of Finding 1); ET-063 (Work Order, Execution Record, both unmodified, commit `9894068d38044ebb1c5b1e10f44880747f64fee9`); IR-078 (session-level, unmodified); IR-075 (organization-independent review of ET-062, Finding F-2, unmodified); IR-077 (unmodified, sealed); ADR-0012 (Accepted, unmodified) Phase K item 7, D7, D12; RCR-007 (Approved, unmodified) REQ-12213, REQ-12215; DOC-004 v1.18.0 (`spec/04-requirements-catalog.md`, unmodified by this review); `spec/governance/traceability-matrix.md` (GOV-008 section, unmodified by this review); RB-1, RB-5 (Discharged by GOV-016, independently reviewed here, Finding 2); RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12 (independently confirmed unchanged, standing); a future governance record ratifying Findings 1 and 2 (**recommended, not performed here**).
