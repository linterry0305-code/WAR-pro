# IR-115 — Organization-Independent Review of GOV-026

## RB-2 (Desktop Shell / GUI / Entry Point / Composition Root) Reconciliation Disposition

| Field | Value |
|---|---|
| Document ID | IR-115 |
| Reviews | GOV-026 (RB-2 Desktop Shell / GUI / entry point / composition root reconciliation disposition), commit `cde8cdb1742c86b109d122aa9a119258b9c290cd` |
| Review type | **Organization-independent.** Different working session, different agent instance. No participation in authoring, authorizing, executing, recording, or committing GOV-026, IR-114, ET-058, IR-059, IR-060, ET-063, IR-078, or IR-079. No transcript continuity with any of those sessions. No prior Agent memory of this Repository's conclusions was relied upon — every claim below was freshly re-derived from the Repository, `git` output, and re-executed validation |
| Status | **Approved with Observation** |
| Date | 2026-08-10 |

## 0. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did you author GOV-026? | No |
| 2 | Did you author its Work Order? | No |
| 3 | Did you author its Execution Record? | No |
| 4 | Did you author IR-114? | No |
| 5 | Did you author ET-058? | No |
| 6 | Did you author IR-060? | No |
| 7 | Did you participate in the RB-2 Scope Derivation? | No |
| 8 | Did you participate in deciding that RB-2 should be discharged? | No |
| 9 | Do you have transcript continuity with the GOV-026 execution session? | No |
| 10 | Do you already know GOV-026's conclusions from agent memory rather than Repository evidence? | No |

All ten answers are **No**. No Stop Condition triggered by this gate. Proceeding.

## 1. Source-of-Truth Rule

The GOV-026 Completion Report, IR-114's conclusion, the SHA/IDs stated in this review's own governing instruction, prior Scope Derivations, and prior Agent memory were **not** accepted as authoritative. Every fact below was independently re-derived from: the Repository working tree, `git` commit objects, IR-058, ET-058, IR-059, IR-060, ET-063, IR-078, IR-079, GOV-011, GOV-016, GOV-017, GOV-025, IR-113, the Requirements Catalog, the Traceability Matrix, and `tasks/RR-002-v0.3.0-release-readiness-review.md`.

## 2. Repository Baseline — independently re-derived

| Check | Observed | Result |
|---|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | Match |
| Branch | `main` | Match |
| HEAD (full SHA) | `cde8cdb1742c86b109d122aa9a119258b9c290cd` | Matches the SHA named in the governing instruction — independently confirmed, not assumed |
| Subject | `docs(gov-026): reconcile rb-2 desktop shell/gui/entry-point/composition-root disposition` | Consistent with GOV-026 |
| Parent | `3b3c0a5b913e8289de5fc74e37d69d7a515b4e4d` (IR-113 commit) | Single parent |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (`v0.2.0`) | ahead 72 / behind 0 |
| Local tags | `v0.1.0`, `v0.2.0` | No `v0.3.0` |
| Remote tags | `v0.1.0`, `v0.2.0` | No `v0.3.0` |
| Working tree | `?? wheelhouse/` only (untracked, pre-existing pip wheel cache — ET-030/IR-025 disclosed decision, not gitignored by design) | No unexplained drift |
| `git diff` / `git diff --cached` | empty | Clean |
| `git diff --check` | clean | No whitespace errors |

No unexplained tracked drift, no unexpected commit after GOV-026, no unexpected `v0.3.0` tag or Release, no publication-state drift. No Stop Condition triggered.

## 3. GOV-026 Commit Verification

`git cat-file -p` and `git diff-tree --name-status` independently re-run against `cde8cdb1742c86b109d122aa9a119258b9c290cd`:

- Single parent: `3b3c0a5b913e8289de5fc74e37d69d7a515b4e4d`. Confirmed.
- Exactly five changed paths, all mode `100644`, no binary:

| Path | Change |
|---|---|
| `spec/04-requirements-catalog.md` | Modified |
| `spec/governance/traceability-matrix.md` | Modified |
| `tasks/GOV-026-...-execution-record.md` | Created |
| `tasks/GOV-026-...-work-order.md` | Created |
| `tasks/IR-114-...md` | Created |

No other substantive change. Matches exactly the authorized scope (Requirements Catalog, Traceability Matrix, GOV-026 Work Order, GOV-026 Execution Record, IR-114).

## 4. RB-2 Literal Criterion — independently reconstructed

Fresh read of `tasks/IR-058-gov-010-independent-governance-closure-review.md:400` (§23):

> `**RB-2** | **Desktop Shell / GUI / entry point / composition root** | **Standing** — no `main.py`, `__main__.py`, `tkinter` GUI, console script, or `[project.scripts]` exists`

Independently judged: this is a bare **existence** criterion over four named artifacts. It does not, on its own text, require a complete Import→Export workflow, report export, packaging, checksum, signing, a startup-failure UI, or release authorization — those are RB-1's, RB-3's, RB-9's, RB-10's, and RB-12's own separate subject matter. No later document (GOV-011, GOV-016, GOV-017, GOV-021, GOV-024, GOV-025) ever amends IR-058 §23's own text; each carries forward a status label under a differently-scoped cycle, not a re-derivation of the criterion. This independently confirms GOV-026 Work Order §5's reconstruction.

## 5. ET-058 Evidence — independently re-read

`desktop_app/shell/main_window.py`, `desktop_app/__main__.py`, `desktop_app/shell/composition.py` read directly from the working tree (not from any record's description):

- `main_window.py`: sole Tkinter-importing module; `Tk()` constructed only inside `create_root()`; `mainloop()` only inside `MainWindow.start()`. Docstring itself asserts import inertness.
- `__main__.py`: 15 lines; the only executable statement is the `__name__ == "__main__"` guard calling `SystemExit(main())`.
- `composition.py`: single composition root, `build_services()`, called from `main()` only; `main()` is also the fail-closed startup boundary, with an explicit `STARTUP_FAILURES` tuple (`ResourceError`, `ValueError`, `OSError`, `GUI_STARTUP_ERRORS`) rather than a wide `except`.

All four literal RB-2 elements (Shell, GUI, entry point, composition root) independently confirmed to exist and match ET-058's own described purpose.

## 6. IR-059 / IR-060 Authority — independently assessed

- **IR-059**: self-discloses session-level, same agent as ET-058's author; explicitly states it does **not** supply organizational independence (its own O-1, "Independence limitation"). Correctly not relied upon as controlling authority by GOV-026.
- **IR-060**: self-declares "different working session, different agent instance; no participation in authoring, authorizing, executing, testing, recording, reviewing, or committing ET-058." Wrote its own independent 11/11-check harness, launched `python -m desktop_app` as a real process twice (forced-failure: `stderr` message, exit `1`; real-services: exit `0`), and independently constructed a real `Tk` root and `ttk.Label`. §29 **Defects: None**. §30 **Conditions: None**. §33 Decision: **Approved with Observation**. §34: organization-independent review **Satisfied**.

IR-060 is valid, sufficient, controlling authority for the existence of all four RB-2 elements.

## 7. ET-063 / IR-078 / IR-079 Role — independently assessed

ET-063/IR-078/IR-079 concern a **frozen PyInstaller `.exe` OS-subprocess launch** (RB-1/RB-3/RB-5 territory) — a real onedir build, `Popen`-launched, exact-PID window match, `WM_CLOSE`-triggered clean exit. Neither ET-063's own Execution Record, IR-078, nor IR-079 mentions RB-2 by ID or claims to satisfy it; all three frame their scope around RB-1/RB-5 and REQ-12213/REQ-12215. RB-2's own literal criterion (§4 above) is fully met by ET-058/IR-060 alone, at source level, without needing a frozen binary at all. **Independent conclusion: ET-063 is corroboration only, not a necessary condition for RB-2's discharge** — it does not change whether RB-2's four elements exist; it only demonstrates the same code path also runs inside a frozen OS process.

## 8. GOV-016 Scope-Boundary Assessment — independently verified

Fresh read of `tasks/GOV-016-et-063-governance-reconciliation-and-requirements-closure-work-order.md`: *"RB-2 is ET-058's own named blocker... neither of which this cycle's authorized scope (ET-063 reconciliation only) extends to reopening... This is disclosed as a boundary, not silently decided; a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so."* This is explicitly an **authorized-scope** limitation, not a merits finding — GOV-016 itself acknowledges "a real Shell/GUI... now demonstrably exist and run." GOV-026 reopening RB-2 under this explicit, disclosed, standing invitation is **governance-legitimate**.

## 9. Core Governance Judgment

**Independent question:** did ET-058, as organization-independently reviewed by IR-060, satisfy RB-2's own literal criterion sufficiently for discharge?

**Independent answer: Yes**, subject to the Observation in §22 below. All four literal elements of IR-058 §23's text are independently confirmed to exist, with IR-060 finding no Defect and no Condition. ET-063/IR-063 are corroboration only (§7); they are not necessary to this conclusion, and this review's decision would be unchanged if they did not exist.

The one point requiring independent scrutiny, not mechanical acceptance: IR-060 itself described RB-2, in its own release-blocker table, as *"advanced at source level only, not discharged — ...no user workflow, no validation presentation, no preview, no export interaction, and no launched packaged binary."* This is a **broader** reading than IR-058 §23's own literal text supports — "user workflow," "preview," and "export interaction" are RB-1's own subject matter (the full Import→Export workflow), not RB-2's four named artifacts. Independently checked: RB-1 was separately discharged (with qualification) by GOV-016/GOV-017 on its own evidence, so the substantive concern behind IR-060's broader gloss is not left uncovered — it is tracked under RB-1's own qualified discharge, not silently dropped. GOV-026's decision to apply RB-2's own literal text, rather than IR-060's broader self-description, is therefore independently judged **correct**, and consistent with the same discipline this Repository applied when GOV-016 discharged RB-1 despite ET-063's own more conservative self-description.

## 10. RB-12 Relationship — independently reconstructed

RB-12 origin: raised **by IR-060 itself** (§31 O-10, §32), not by GOV-026 or any later cycle: *"No GUI-visible fatal-error surface. Startup failures report only on `stderr`... Must be resolved by the packaging or error-presentation phase before any Desktop release — **not** before ET-058's source-level closure."* This is a narrow, specific gap (pre-`Tk`-root startup failures are silent in a windowed/`--noconsole` build), not a restatement of RB-2. No document in the Repository (GOV-011 forward) treats RB-12 as a precondition for RB-2's discharge; every enumeration lists them as independent, side-by-side Standing blockers. **Independent conclusion: RB-12 Standing does not block RB-2 discharge.** GOV-026's own qualification wording ("validation/error-presentation completeness beyond the root-exists-only dialog") is a slightly generalized paraphrase of IR-060's narrower original wording; not a material misstatement, but noted as Observation O-2 below for a future reader's precision.

## 11. Qualification Assessment

GOV-026's discharge wording (Work Order §14, byte-identical in the Execution Record §4) is limited to: Shell/GUI/entry-point/composition-root existence and source-level correctness, per IR-060, corroborated at the real-process tier by ET-063/IR-079. It explicitly excludes: the full frozen-process workflow (RB-1), pre-root error-presentation completeness (RB-12), packaging (RB-3), checksum (RB-4), SBOM (RB-7), offline security review (RB-6), unsigned-binary disclosure (RB-8), Release Gate (RB-9), push/tag/Release authorization (RB-11), and overall release readiness. **Independently confirmed accurate and correctly bounded** — it neither overclaims release-readiness nor is so narrow as to be empty (all four literal elements are genuinely, independently verified).

## 12. Requirement State Preservation

`spec/04-requirements-catalog.md`'s Constraints bullet re-read: REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220, REQ-12222 retain exactly the status string recorded before this cycle ("partially implemented" / component-and-integration level, GOV-011 forward). No Requirement ID added, withdrawn, renumbered, or reworded by GOV-026.

## 13. Catalog Append-Only Audit

Independently diffed `spec/04-requirements-catalog.md` between `3b3c0a5b9…` and `cde8cdb17…`: exactly a `Version` metadata bump (`1.25.0` → `1.26.0`) and one appended Revision History table row (`1.26.0 | 2026-08-10 | **GOV-026** ...`). No prior row edited, reordered, or removed.

## 14. Matrix Append-Only Audit

Independently diffed `spec/governance/traceability-matrix.md` at the character level (common-prefix comparison, not line-level `diff`, to rule out silent mid-line edits): both changed lines — the GOV-008 narrative paragraph and the REQ-12201..12222 Status cell — have their **entire pre-existing text preserved as an exact prefix**, with new text appended immediately before the line's closing content/`|`. No character of prior text was altered, reordered, or removed. **Confirmed append-only at the byte level**, not merely at the line-count level.

## 15. RB-1–RB-12 Preservation

Independently re-read the current Catalog/Matrix RB registry: RB-1 Discharged (qualified, GOV-016/GOV-017); **RB-2 Discharged (qualified, GOV-026 — this cycle)**; RB-3 Discharged (qualified, GOV-025); RB-4 Standing; RB-5 Discharged (GOV-016); RB-6 Discharged (qualified, GOV-020); RB-7 Discharged (qualified, GOV-024); RB-8 Discharged (GOV-019); RB-9 Standing; RB-10 Standing; RB-11 Standing; RB-12 Standing. No covert secondary mutation found — only RB-2's own status changed by this cycle.

## 16. RR-002 Boundary

`tasks/RR-002-v0.3.0-release-readiness-review.md` — `git log` shows exactly one commit touching this file (`2f118f5`, its authoring commit); GOV-026's commit does not appear in its history. Byte-unchanged. Gate Decision remains, verbatim, **Not Ready**.

## 17. Release Readiness Preservation

No `v0.3.0` tag, local or remote (independently re-confirmed, §2). `main` remains ahead of `origin/main` (72 commits) with no push performed. No "Approved for Release" statement anywhere in GOV-026's changed files. RB-4, RB-9, RB-10, RB-11, and RB-12 each independently remain sufficient standing blockers even with RB-2 now discharged. **v0.3.0 remains not release-ready.**

## 18. Code / Rebuild Boundary

GOV-026's changed-file set (§3) contains no `desktop_app/**`, test, `.spec`, or `pyproject.toml` path. No rebuild, PyInstaller invocation, or artifact mutation is evidenced anywhere in the commit.

## 19. Work Order Integrity

Fresh read of the GOV-026 Work Order confirms: RB-2-only scope (§3, §17); ET-058 as primary evidence, ET-063 explicitly bounded to corroboration (§9); RB-12 separation stated explicitly (§13); qualification specified in advance (§14); append-only rule stated in advance (§16); no-other-RB and no-code rules stated in advance (§17, §3); release-readiness preservation stated in advance (§17); Stop Conditions enumerated (§19); and a review requirement acknowledging this cycle is session-level and that organization-independent review remains pending (§20) — which this document now supplies.

## 20. IR-114 Assessment

IR-114 correctly and explicitly discloses non-independence (§0: "Yes" to same-session authorship, "No" to organization-independence). Its Findings (O-1, O-2) correctly flag both its own non-independence and the central literal-vs-broader judgment call as items for a future organization-independent reviewer — exactly the review this document now performs. No false independence claim found. No overlooked substantive defect found in IR-114's own scope.

## 21. Fresh Validation

- `pytest -q` (independently re-run, this session): **557 passed, 7 skipped, 2 pre-existing warnings, 0 failed.**
- `pip check`: **No broken requirements found.**
- `git diff --check`: clean.
- Catalog / Matrix consistency: confirmed (§13, §14).
- No binary tracked in the GOV-026 commit (§3).
- No `v0.3.0` local or remote tag (§2).
- GitHub Releases via API: **not queried** — no network action is required or authorized by this review's own boundary (local-commit-only, no push); the absence of a local/remote `v0.3.0` tag is independently sufficient to confirm no release has been cut.
- No push performed by this review before the point of its own commit (§26).
- No artifact mutation.

## 22. Findings

| ID | Classification | Summary |
|---|---|---|
| **O-1** | Observation | GOV-026's central judgment call — applying this Repository's literal-satisfaction discharge doctrine to RB-2 over IR-060's own broader, more conservative self-description — is independently reviewed here and found sound (§9), because the concern behind IR-060's broader reading (workflow, preview, export) is separately tracked and already qualified-discharged under RB-1, not left uncovered. Recorded so this reasoning is available to any subsequent reviewer rather than needing to be re-derived. |
| **O-2** | Observation, minor | GOV-026's RB-12 qualification phrase ("validation/error-presentation completeness beyond the root-exists-only dialog") is a generalized paraphrase of IR-060's own narrower original RB-12 wording ("no GUI-visible fatal-error surface" for startup failures). Not a material misstatement — RB-12's own recorded scope is unchanged by GOV-026 — but a future Catalog/Matrix edit touching RB-12 should re-anchor to IR-060's original wording rather than to GOV-026's paraphrase. |
| **I-1** | Informational | Untracked `wheelhouse/` directory present throughout (pre-existing pip wheel cache, ET-030/IR-025 disclosed decision, not gitignored by design). Confirmed unrelated to and untouched by GOV-026. |

No Minor Nonconformance, no Major Nonconformance, no Blocking Finding identified. Literal criterion correctness: confirmed. ET-058 sufficiency: confirmed. IR-060 authority: confirmed. Role of ET-063: confirmed corroboration-only. GOV-016 reopening legitimacy: confirmed. RB-12 separation: confirmed. Qualification wording: confirmed accurate (O-2 noted, non-blocking). Catalog/Matrix correctness: confirmed append-only at byte level. Other-RB preservation: confirmed. Release-readiness preservation: confirmed.

## 23. Final Decision

```
Approved with Observation
```

1. **GOV-026 是否正確 discharge RB-2？** Yes.
2. **RB-2 literal criterion是否被正確重建？** Yes — verbatim match to IR-058 §23, independently re-derived.
3. **ET-058 / IR-060 是否足夠？** Yes — organization-independent, no Defect, no Condition, all four literal elements independently confirmed Met.
4. **ET-063 是否只是 corroborating？** Yes — independently confirmed not necessary to the conclusion.
5. **RB-12 是否正確保持獨立？** Yes.
6. **qualification是否正確？** Yes (O-2 notes a minor wording-precision point, non-blocking).
7. **Catalog / Matrix更新是否正確？** Yes — independently confirmed append-only at the byte level.
8. **是否需要 remediation？** No.
9. **RB-2是否可以正式視為 Discharged？** Yes, with the qualification stated in GOV-026 §14 / Execution Record §4, now organization-independently confirmed by this review.

Approval here does **not** constitute: RB-12 discharge, RB-9 discharge, RB-4/RB-10/RB-11 discharge, release-readiness, or publication authority.

## 24. Remediation Determination

None required. Two Observations recorded for future-reader precision; neither is a Defect or blocking Condition.

## 25. Formal RB-2 Status

**RB-2: Discharged, with Qualification** — independently confirmed by this review. Qualification text as recorded in GOV-026 Execution Record §4 remains controlling.

## Explicit Non-Actions

This review did **not**: modify GOV-026, IR-114, ET-058, ET-063, the Requirements Catalog, or the Traceability Matrix; modify Requirement or RB state beyond reading it; modify `desktop_app/**`, any test file, `.spec`, or `pyproject.toml`; rebuild or invoke PyInstaller; authorize, imply, or perform publication, push, tag, or GitHub Release; discharge or alter RB-1, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, or RB-12; make any release-readiness claim.

## Files Created

This review created only itself (`tasks/IR-115-organization-independent-review-of-gov-026-rb-2-desktop-shell-gui-entry-point-composition-root-reconciliation-disposition.md`). No other file was created or modified.

## Traceability

GOV-026 Work Order · GOV-026 Execution Record · IR-114 · IR-058 §23 · ET-058 · IR-059 · IR-060 · ET-063 · IR-078 · IR-079 · GOV-016 §5 · GOV-017 · GOV-025 / IR-112 / IR-113 (precedent) · `spec/04-requirements-catalog.md` · `spec/governance/traceability-matrix.md` · `tasks/RR-002-v0.3.0-release-readiness-review.md`
