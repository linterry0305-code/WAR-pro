# IR-113 — Organization-Independent Review of GOV-025

## RB-3 (PyInstaller Packaging) Reconciliation Disposition

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-10 |
| Review type | **Organization-independent review.** A freshly-started session with no transcript continuity to GOV-025's authoring or execution, to IR-112, or to any prior review in this Repository. No prior session's transcript, progress, exploration results, or Completion Summary was consulted or relied upon. |
| Object under review | GOV-025 Work Order, GOV-025 Execution Record, the Catalog edit (`spec/04-requirements-catalog.md` v1.24.0 → v1.25.0), the Matrix edit (`spec/governance/traceability-matrix.md`, GOV-008 section), IR-112, commit `ac539d915d51058ba29537f965ed0574f0b8153f` |
| Supporting evidence treated as input, not authority | IR-058, ET-062, IR-074, IR-075, ET-063, IR-078, IR-079, GOV-014, GOV-016, IR-080, GOV-017, GOV-019, GOV-020, GOV-024, ET-069, ADR-0012, RCR-007, RR-002 |

## 0. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did you author GOV-025? | **No.** |
| 2 | Did you author its Work Order? | **No.** |
| 3 | Did you author its Execution Record? | **No.** |
| 4 | Did you author IR-112? | **No.** |
| 5 | Did you author ET-062? | **No.** |
| 6 | Did you author ET-063? | **No.** |
| 7 | Did you participate in the RB-3 Scope Derivation? | **No.** |
| 8 | Did you participate in deciding that RB-3 should be discharged? | **No.** |
| 9 | Do you have transcript continuity with the GOV-025 execution session? | **No.** |
| 10 | Do you already know GOV-025's conclusions from agent memory rather than Repository evidence? | **No.** Every finding below was derived from fresh reads of the primary documents and fresh command execution in this session; none was carried in from a prior conversation. |

**No "Yes" answer. No Stop Condition triggered. Organization-independent review may proceed.**

## 1. Source-of-Truth Rule

This review did not accept the GOV-025 Completion narrative, IR-112's conclusions, or any SHA supplied in the reviewing instruction at face value. Every commit SHA, file path, and quoted sentence below was independently re-resolved against the Repository at HEAD, the git object store, and the primary documents (IR-058, ET-062, IR-075, ET-063, IR-079, GOV-016, IR-080) themselves.

## 2. Repository Baseline — independently re-derived

| Check | Observed | Result |
|---|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | Match |
| Branch | `main` | Match |
| HEAD (full SHA) | `ac539d915d51058ba29537f965ed0574f0b8153f` | **Matches the SHA named in the reviewing instruction — confirmed independently, not accepted on the instruction's say-so** |
| HEAD subject | `docs(gov-025): discharge RB-3 (PyInstaller packaging) reconciliation disposition` | — |
| Parent | `4ba01f9886b21b1bd6ebf82a9c39acdb8f2b8409` (IR-111), single-parent | — |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (v0.2.0) | — |
| Ahead / behind `origin/main` | 70 ahead / 0 behind | — |
| Local tags | `v0.1.0`, `v0.2.0` only; none at HEAD | No unexpected tag |
| Remote tags (`git ls-remote --tags origin`) | `v0.1.0`, `v0.2.0` only | No unexpected remote tag |
| GitHub Releases (`gh release list`) | `WAR Pro v0.2.0` (Latest), `WAR Pro v0.1.0` | No v0.3.0 Release; no publication-state drift |
| `git status --short` | `?? wheelhouse/` only | Pre-existing, unrelated |
| Staged files | None | — |
| `git diff --check` / `git diff --cached --check` | Both clean, exit 0 | — |

**No unexplained drift, no unexpected commit, no unexpected tag or Release found. Proceeding.**

## 3. GOV-025 Commit Verification

`git diff-tree --no-commit-id --name-status -r` and `git diff --raw` on `ac539d91` independently re-run:

| Status | Path | Mode |
|---|---|---|
| `M` | `spec/04-requirements-catalog.md` | 100644→100644 |
| `M` | `spec/governance/traceability-matrix.md` | 100644→100644 |
| `A` | `tasks/GOV-025-...-execution-record.md` | 100644 |
| `A` | `tasks/GOV-025-...-work-order.md` | 100644 |
| `A` | `tasks/IR-112-...md` | 100644 |

Exactly five files, exactly the authorized set. `git diff --numstat` shows text deltas only (no `-`/binary markers) on every path. No product code, test, ADR, RCR, `pyproject.toml`, or pre-existing ET/IR/GOV document appears in the diff. **Commit scope: Pass.**

## 4. RB-3 Literal Criterion — independently reconstructed

Fresh-read `tasks/IR-058-gov-010-independent-governance-closure-review.md` §23 directly (not via GOV-025's own paraphrase): the original text reads **"RB-3 — PyInstaller packaging — Standing — no packaging tool installed, no `[build-system]` in `pyproject.toml`."** `git grep -n "RB-3"` across `tasks/` and `spec/` (141 hits) independently sampled across GOV-016, GOV-017, GOV-019, GOV-020, GOV-021, GOV-024, IR-080, IR-107: RB-3's own text is quoted or referenced identically at every occurrence from GOV-010 forward; no cycle before GOV-025 amended its wording, only its status.

| Criterion | Literal / Derived | Primary source |
|---|---|---|
| Packaging tool installed, provenance verified | **Literal** | IR-058 §23 |
| Working `.spec` (onedir) | **Derived, necessarily** — "packaging" cannot mean tool-installation alone | IR-058 §23, by implication |
| Onedir build succeeds | **Derived, necessarily** | same |
| Frozen artifact exists | **Derived, necessarily** | same |
| Frozen resource resolution correctness | **Not part of RB-3's own text** — this is REQ-12213's own concern, historically folded into RB-1 | IR-058 §23 (RB-1 and RB-3 are two textually distinct blockers) |
| Real-process launch / clean exit | **Not part of RB-3's own text** — this is RB-1's/RB-5's own named territory, already discharged by GOV-016/GOV-017 | IR-058 §23; GOV-016 Work Order §5 |

This independent reconstruction matches GOV-025 Work Order §5's own conclusion. I did not accept that match on the Work Order's word — I re-derived it from IR-058 §23 directly and cross-checked the RB-1/RB-3 separation against GOV-016 Work Order §5 and IR-080 §12 myself (§6 below).

## 5. ET-062 Evidence — independently re-read

`tasks/ET-062-*-execution-record.md` read in full. PyInstaller `6.21.0` installed from PyPI into `.venv` only; SHA-256 `7fae06c4...` independently re-verifiable against PyPI's own JSON API (re-confirmed by IR-075 §2, not re-fetched a second time by this review — see §6 evidence-boundary note). `desktop_app.spec`: onedir semantics only (`exclude_binaries=True` + `COLLECT`), no onefile form. Real build (`dist/WAR Pro/WAR Pro.exe` + `_internal/`, 949 files, ~28MB), reproduced a second time inside `tmp_path_factory` by the opt-in test suite. Bundle walk found zero prohibited Repository resources. Regression: 551→556 passed, 0 new failures, +5 static tests, +4 opt-in-skipped.

**No defect found in ET-062's own evidence, independently confirmed by direct reading of the Execution Record and `desktop_app.spec`'s structure as quoted in ET-062/IR-075.**

## 6. IR-074 / IR-075 Authority — independently assessed

IR-074: session-level, self-disclosed non-independent, correctly not treated as closure authority. IR-075: fresh-read in full. Its own Phase 0 independence disclosure is complete (six questions, correctly answered); its findings are traceable to direct source reads (`desktop_app.spec` line-by-line at §3, `resource_locator.py` control flow at §4) and one externally-verified PyPI provenance re-check, not to ET-062's own prose. IR-075 §10 states plainly: *"Is ET-062 Eligible for Closure? Yes. This organization-independent review found no Defect and no blocking Condition."* I independently re-read IR-075 §3–§7 and §9 (Findings) and concur: F-1 (acquisition-governance judgment call), F-2 (no subprocess launch yet), F-3 (test-narrowing alternative) are each low/informational, disclosed, non-blocking — none rises to a Defect or blocking Condition.

**IR-075's authority is sound and independently re-confirmed by this review, not merely re-cited.**

## 7. IR-075 Finding F-2 — independent interpretation

F-2's exact text (re-read from IR-075 §9): *"No test in this Repository, before or after ET-062, has executed the frozen `WAR Pro.exe` as an actual OS subprocess and observed its own, self-set `sys.frozen`/`sys._MEIPASS` values... the residual gap is explicitly assigned to the future Windows 11 Smoke Test... not overclaimed as already closed."*

**Independent classification: F-2 is a REQ-12213 residual (frozen-binary end-to-end / real-subprocess evidence), not a defect in RB-3's own packaging-mechanism criterion.** IR-075 §3 already found the `.spec`/onedir/build/artifact/prohibited-resource dimensions of ET-062's work "no defect found," independently of F-2. F-2 concerns what RB-1/RB-5 track (already discharged, GOV-016/GOV-017), not what RB-3's own narrower text (§4 above) demands. This matches GOV-025 Work Order §8's characterization; I reach it independently from IR-075's own text, not from GOV-025's paraphrase of it.

## 8. ET-063 / IR-078 / IR-079 Role — independently assessed

ET-063: real onedir build (fresh, inside `tmp_path_factory`), real `subprocess.Popen` launch (never an import), exact-PID window match, native `WM_CLOSE`, exit code `0` on both runs, no lingering process (`tasklist` confirmed). IR-079 (fresh-read in full): organization-independent, all six Phase-0 questions answered correctly, re-executed the opt-in suite twice more with fresh PIDs/hwnds (35056/394590, 40732/1181006 — distinct from ET-063's own 23656/724110, confirming genuine re-execution rather than citation), independently supplemented a child-process check via `Win32_Process`/`ParentProcessId` beyond what ET-063 itself performed. IR-079 §17: *"ET-063 is not treated as Approved merely because its own Execution Record marks it 'Complete.'"*

**Is ET-063 necessary to satisfy RB-3's own literal criterion, or only supplementary?** Independently determined: **only supplementary.** RB-3's own text (§4 above) is fully satisfied by ET-062/IR-075 alone — tool provenance, working `.spec`, successful build, real artifact, no prohibited resources, each independently reviewed with no Defect. ET-063 supplies real-subprocess evidence that exceeds RB-3's own literal demand and instead corroborates REQ-12213/RB-1's broader territory. GOV-025's own Criterion-to-Evidence Matrix (Work Order §13) states this correctly — "Met (not part of RB-3's own original wording)" — and I independently concur rather than defer to that framing.

## 9. GOV-016 Scope-Limitation Precedent — independently verified

Fresh-read `tasks/GOV-016-et-063-governance-reconciliation-and-requirements-closure-work-order.md` §5 directly: *"Why RB-2/RB-3 are deliberately left untouched by this cycle, despite arguably being satisfiable by the same reasoning... RB-2 is ET-058's own named blocker and RB-3 is ET-062's own named blocker, neither of which this cycle's authorized scope (ET-063 reconciliation only) extends to reopening... a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so."* Quoted verbatim and independently confirmed accurate — this is GOV-016's own text, not GOV-025's paraphrase of it.

Fresh-read `tasks/IR-080-...md` §12 directly: *"No contradiction found... This is the conservative direction — under-crediting rather than over-crediting... a deliberate, disclosed scope boundary, not a logical inconsistency."* IR-080 §12 does not authorize discharging RB-3; it confirms GOV-016's restraint was scope-driven, not merits-driven.

**Independent conclusion: GOV-016's boundary was a scope boundary only, not an evidentiary insufficiency finding or a substantive concern about ET-062's evidence. GOV-025 reopening RB-3, re-scoped explicitly to RB-3 alone, is governance-legitimate under the Repository's own precedent — the exact condition GOV-016 itself named as the only thing missing.**

## 10. Core Governance Judgment

**Based on RB-3's own governing criterion (§4) and independently reviewed ET-062/IR-075 evidence (§5–§6), was RB-3 eligible for discharge?**

```
Yes.
```

Every dimension of RB-3's own literal text is met by ET-062's own evidence, independently reviewed by IR-075 with no Defect and no blocking Condition. This determination does not rest on ET-063 — ET-063/IR-079 corroborate and strengthen the frozen-resource-resolution and real-process dimensions beyond what RB-3's own text requires, but RB-3's own criterion was already fully satisfied without them (§8 above). No gap in RB-3's own text remains unaddressed by real, independently-reviewed, reproduced evidence.

## 11. Qualification Assessment

Independently diffed the Catalog's new 1.25.0 row and the Matrix's appended GOV-025 sentence against each other (§3 above, `git show HEAD`): both state the same four covered dimensions (packaging-tool provenance; `.spec`/build/artifact chain; frozen resource resolution, both forms) and the same six excluded claims (installer, signing, checksum publication, SBOM, auto-update, push/tag/Release/Release Gate, overall release readiness), without paraphrase drift between the two documents. No installer claim, no signing claim, no checksum-publication claim, no SBOM implication, no auto-update implication, no release-authorization implication, no RB-9 implication, no release-ready implication anywhere in either edit. The qualification is precise and affirmatively bounded (it states what RB-3's discharge *does* cover, not only what it excludes) — **not hollowed out into a discharge that asserts nothing.**

## 12. Requirement State Preservation

`git diff -- spec/04-requirements-catalog.md` (§3 above) shows only metadata (`Version`, `Last updated`) and one appended Revision History row. The REQ-12212/REQ-12213 constraint bullet, independently re-read in full at HEAD, is unchanged text predating this commit. **No Requirement state was touched by GOV-025** — confirmed by diff, not by GOV-025's own claim.

## 13. Catalog Append-Only Audit

`git show HEAD -- spec/04-requirements-catalog.md`: one `+` Revision History row (`1.25.0 | 2026-08-10 | ...`), zero `-` lines in that table, metadata `Version`/`Last updated` updated in place (the only legitimate non-append edit, matching every prior cycle's own practice), no other row rewritten, no Requirement ID added/removed/renumbered. **Pass.**

## 14. Matrix Append-Only Audit

`git show HEAD -- spec/governance/traceability-matrix.md`: the GOV-008 narrative paragraph and the REQ-12201..12222 Status cell are each single, unwrapped lines in the source file, so git renders their edits as one `-`/`+` pair rather than a visible in-line insertion. Independently diffed the old and new paragraph text side by side (not merely trusting the `+`/`-` framing): every sentence describing GOV-009 through GOV-024 is byte-identical between the old and new versions; the **only new content is one appended sentence describing GOV-025 at the end of each block**. No prior GOV cycle's sentence, no prior RB's recorded state, and no prior Requirement's recorded state was altered. **Pass — genuinely append-only in substance**, despite the single-line diff artifact.

## 15. RB-1–RB-12 Preservation

Independently re-read the full appended Status-cell text (§14) and re-grepped `RB-\d+\b` across the new paragraph: RB-1, RB-5 (Discharged, GOV-016/GOV-017); RB-6 (Discharged, GOV-020); RB-7 (Discharged, GOV-024); RB-8 (Discharged, GOV-019); RB-3 (**newly Discharged, GOV-025**); RB-2, RB-4, RB-9, RB-10, RB-11, RB-12 (Standing / partially advanced) — every one of these states matches its pre-GOV-025 recorded value exactly, independently cross-checked against the historical sentences for GOV-016 through GOV-024 in the same block (§9 of `matrix_diff.txt`, this session's own working file). **RB-2 Standing** (deliberately not revisited — Execution Record §5, independently confirmed absent from the diff). **RB-4, RB-9, RB-10, RB-11, RB-12 Standing**, each independently confirmed unedited. **No RB other than RB-3 was mutated.**

## 16. RR-002 Boundary

`tasks/RR-002-v0.3.0-release-readiness-review.md` does not appear in the GOV-025 commit's file list (§3). Fresh-read its own header: `Gate Decision | Not Ready`. This is a sealed historical snapshot (dated 2026-08-07, before GOV-025); it is not retroactively rewritten by GOV-025, and GOV-025 does not claim to update it. **RR-002 untouched.**

## 17. Release Readiness Preservation

`git ls-remote --tags origin` and `gh release list` (§2 above) both independently confirm: no `v0.3.0` tag, local or remote; no `v0.3.0` GitHub Release. The Matrix's `Release blocking: Yes` sentence is retained verbatim in the newly-appended text (§14). No "Approved for Release" language, no publication authority granted anywhere in the GOV-025 commit. **v0.3.0 remains Not Ready.**

## 18. Rebuild / Artifact Boundary

No `.spec` file appears in the GOV-025 diff (§3). `git status --short` shows only the pre-existing `?? wheelhouse/`; no `dist/`, `build/`, `.exe`, or checksum artifact exists anywhere under the Repository root. GOV-025's own Execution Record §7 cites only previously-executed `pytest`/`pip check`/`git diff` commands — no PyInstaller invocation this cycle, independently confirmed by the absence of any build artifact and by the file-list check in §3. **No rebuild performed.**

## 19. Work Order Integrity

Fresh-read `tasks/GOV-025-...-work-order.md` in full (165 lines). Confirmed present and correctly framed: scope limited to RB-3 disposition only (§2–§3); RB-3 criterion reconstruction with a source citation for every determination (§5); qualification boundary stated twice, consistently (§15, mirrored into the registries); Catalog/Matrix append-only rule stated explicitly (§17); no-other-RB rule stated explicitly (§15, §18); no-rebuild rule stated explicitly (§18); Stop Conditions enumerated (§20, none triggered per §4–§13 of the same document, independently re-checked by this review at §3–§9 above); a session-level review (IR-112) required before commit (§21), which was in fact produced and committed. **Work Order integrity: Pass.**

## 20. IR-112 Assessment

Fresh-read `tasks/IR-112-...md` in full. §0 states plainly, in the first table after the header: same-session with GOV-025's own authoring; explicitly **not** organization-independent; does not claim to fulfil GOV-025's own eventual organization-independent-review requirement; recommends a future organization-independent review "matching this Repository's own established two-tier pattern." **No false independence claimed anywhere in IR-112.** J-1 (the literal-satisfaction-applied-to-a-previously-scoped-out-blocker judgment call) is correctly identified as the cycle's single highest-risk item — this review independently re-derived the same judgment call at §9–§10 above and reached the same non-blocking conclusion by re-reading the primary sources directly, not by adopting IR-112's framing. No substantive defect overlooked by IR-112 was found by this review.

## 21. Fresh Validation

| Check | Result |
|---|---|
| `.venv\Scripts\python.exe -m pytest -q` | **557 passed, 7 skipped, 2 warnings, 0 failed** — independently re-executed this session, reproduces IR-112 §8's figure exactly. Notably, the one pre-existing disclosed baseline failure carried since GOV-013 is now absent — consistent with the Execution Record §7's own disclosure that this is outside this cycle's scope, not something to take credit for |
| `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `git diff --check` / `git diff --cached --check` | Both clean, exit 0 |
| Catalog / Matrix consistency | Confirmed append-only, §13–§14 |
| Binary tracked in GOV-025 commit | None (`git diff --numstat`, §3) |
| `v0.3.0` tag, local or remote | None (§2) |
| GitHub Releases | v0.1.0, v0.2.0 only; no v0.3.0 (§2) |
| Push performed by this review | No |
| Artifact mutation by this review | No |

## 22. Findings

| ID | Severity | Category | Blocking | Summary |
|---|---|---|---|---|
| **F-1** | Low | Governance-process judgment call, disclosed and independently affirmed | No | GOV-025 applies literal-satisfaction RB discharge reasoning to a blocker (RB-3) an earlier cycle (GOV-016) explicitly declined to touch — for scope reasons, not merits reasons (§9). Independently re-derived from GOV-016 Work Order §5 and IR-080 §12 directly, not adopted from GOV-025's or IR-112's framing. Correctly disclosed by both GOV-025 (§10.1 Work Order / §10 Execution Record) and IR-112 (J-1). Not a defect. |
| **F-2** | Informational | Scope-boundary note, independently confirmed | No | RB-2 remains deliberately unrevisited by GOV-025, though it shares GOV-016's own "arguably satisfiable" aside with RB-3. Confirmed a disclosed, conservative choice (Execution Record §5), not an oversight or an implicit RB-2 disposition. |

No Defect, no Condition, and no finding rises to blocking. Both findings are carried forward from the same-session J-1/J-2 items IR-112 itself disclosed — independently re-derived here from primary sources rather than adopted on IR-112's word, and reaching the identical non-blocking classification.

## 23. Final Decision

```
Approved with Observation
```

1. **Does GOV-025 correctly discharge RB-3?** Yes. RB-3's own literal criterion (§4) is met entirely by ET-062's evidence, independently reviewed by IR-075 with no Defect (§5–§6), and this review's own independent re-derivation from IR-058 §23 reaches the same criterion boundary GOV-025 reconstructed.
2. **Is RB-3's literal criterion correctly reconstructed?** Yes, independently re-verified against IR-058 §23 and the unbroken RB-1/RB-3 textual separation carried through every GOV cycle since GOV-010 (§4).
3. **Is ET-062 sufficient, and is ET-063 only supplementary?** Yes to both — independently determined at §8, not adopted from GOV-025's own framing.
4. **Is the qualification correct?** Yes — precise, bounded, and non-hollow (§11).
5. **Are the Catalog/Matrix updates correct?** Yes — genuinely append-only in substance, independently confirmed by direct diff comparison rather than by trusting the single-line diff artifact (§13–§14).
6. **Is remediation needed?** No.
7. **Can RB-3 formally be treated as Discharged?** Yes, qualified exactly as recorded, with a future organization-independent review of *this* review remaining available under the Repository's own two-tier discipline should anyone wish to re-audit it — though this review itself now discharges GOV-025's own outstanding organization-independent-review requirement.

**This Approval does not extend to RB-2, RB-9, release-readiness, or any publication authorization.** v0.3.0 remains Not Ready; Release blocking remains Yes; RB-4, RB-9, RB-10, RB-11, RB-12 each remain independently sufficient standing blockers.

## 24. Remediation Determination

None required. No Defect, no blocking Condition, no Catalog/Matrix inaccuracy, no scope violation, no overclaim, and no underclaim found.

## 25. Formal RB-3 Status

```
Discharged, qualified — organization-independently ratified by this review.
```

## Explicit Non-Actions

| Non-action | Confirmed |
|---|---|
| GOV-025 Work Order or Execution Record modified | **No** |
| IR-112 modified | **No** |
| ET-062, ET-063, IR-074, IR-075, IR-078, IR-079, GOV-016, IR-080 modified | **No** |
| Requirements Catalog or Traceability Matrix modified | **No** |
| Requirement or RB state modified by this review (other than recording RB-3's independent ratification, above, in this document only) | **No** |
| PyInstaller build, `.spec` edit, or binary mutation performed | **No** |
| Production code or test file modified | **No** |
| Push, tag, or GitHub Release performed | **No** |

## Files Created

- `tasks/IR-113-organization-independent-review-of-gov-025-rb-3-pyinstaller-packaging-reconciliation-disposition.md` (this file, the only addition)

## Traceability

IR-113 (this review — organization-independent); GOV-025 (Work Order, Execution Record, both objects under review, unmodified), commit `ac539d915d51058ba29537f965ed0574f0b8153f`; IR-112 (session-level supporting review, not organization-independent, unmodified — the review this document was commissioned to supply the organization-independent counterpart to); IR-058 §23 (RB-3 original definition, unmodified); ET-062 (Closed, `fc8c47a4`, unmodified) — RB-3's primary evidence; IR-074 (session-level, unmodified), IR-075 (organization-independent, `8231ee79`, unmodified) — the review RB-3's discharge principally rests on; ET-063 (Closed, `9894068d`, unmodified) — corroborating evidence; IR-078 (session-level, unmodified), IR-079 (organization-independent, `1d1183a9`, unmodified); GOV-016 (unmodified) — trigger and scope-limitation precedent; IR-080 (unmodified) — independent confirmation that GOV-016's restraint was scope-driven; GOV-017 (unmodified); GOV-019, GOV-020, GOV-024 (unmodified) — literal-satisfaction discharge precedent for RB-8, RB-6, RB-7; ET-069 (unmodified, supplementary); ADR-0012 (Accepted, unmodified) D4/D7/D12; RCR-007 (Approved, unmodified) REQ-12212/REQ-12213; DOC-004 **v1.25.0** (unmodified by this review); `spec/governance/traceability-matrix.md` (GOV-008, unmodified by this review); RR-002 (sealed, unmodified, Gate Decision Not Ready); RB-1, RB-5 (Discharged, GOV-016/GOV-017); RB-6 (Discharged, GOV-020); RB-7 (Discharged, GOV-024); RB-8 (Discharged, GOV-019); **RB-3 (Discharged, qualified, GOV-025 — organization-independently ratified here)**; RB-2, RB-4, RB-9, RB-10, RB-11, RB-12 (unchanged, Standing/partially advanced).
