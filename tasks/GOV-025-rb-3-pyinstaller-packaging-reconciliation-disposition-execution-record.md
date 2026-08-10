# GOV-025 - RB-3 (PyInstaller Packaging) Reconciliation Disposition (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-025-rb-3-pyinstaller-packaging-reconciliation-disposition-work-order.md` |
| Date | 2026-08-10 |
| Type | Governance Reconciliation / Release Blocker Disposition — no Runtime Development, no rebuild |
| Discharges | **RB-3** ("PyInstaller packaging") |
| Does **not** discharge | RB-2, RB-4, RB-9, RB-10, RB-11, RB-12 (Standing/partially advanced, unchanged); RB-1, RB-5 (Discharged, GOV-016/GOV-017, unchanged); RB-6 (Discharged, GOV-020, unchanged); RB-7 (Discharged, GOV-024, unchanged); RB-8 (Discharged, GOV-019, unchanged); no Requirement status is changed; no checksum, security review, signing, publication, or Release Gate action is claimed; v0.3.0 remains not release-ready |

## 1. Repository Reconstruction — independently re-performed

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD before this cycle's own writes | `4ba01f9886b21b1bd6ebf82a9c39acdb8f2b8409` | IR-111's own commit | Match |
| HEAD subject | `docs(ir-111): organization-independently review gov-024 rb-7 sbom reconciliation disposition` | — | Match |
| HEAD parent | `8d905f61ee20fc11fdd5d0e30473eace301c01f3` (GOV-024) | — | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — | Match |
| Ahead / behind | 69 / 0 | — | Match |
| Tags | `v0.1.0`, `v0.2.0`, none at HEAD | no unexpected tag | Match |
| `git status --short` before this cycle's writes | `?? wheelhouse/` only | only `wheelhouse/` | Match |
| `git diff --check` | Clean, exit 0 | Clean | Match |
| `tasks/GOV-025*`, `tasks/IR-112*` | None existed | Unclaimed | Match |

**No divergence found. No Stop Condition triggered.**

## 2. Documents Re-Read in Full This Session (primary sources, not summaries)

`tasks/IR-058-gov-010-independent-governance-closure-review.md` (full, §23); `tasks/ET-062-*-work-order.md` and `-execution-record.md` (full); `tasks/IR-074-*.md` and `tasks/IR-075-*.md` (full); `tasks/ET-063-*-work-order.md` and `-execution-record.md` (full); `tasks/IR-078-*.md` and `tasks/IR-079-*.md` (full); `tasks/GOV-014-*-work-order.md`, `-execution-record.md`; `tasks/GOV-015-*` (work order, execution record, freeze evidence); `tasks/GOV-016-*-work-order.md` and `-execution-record.md` (full — the trigger for this cycle); `tasks/IR-080-*.md` (full); `tasks/GOV-017-*` (work order, execution record); `tasks/IR-081-*.md`; `tasks/GOV-018-*`, `GOV-019-*`, `GOV-020-*`, `GOV-021-*`, `GOV-022-*`, `GOV-023-*`, `GOV-024-*` (execution records, RB-state disposition sections); `tasks/IR-107-*.md`, `tasks/IR-111-*.md` (RB-3 status re-confirmations); `tasks/RR-002-*.md` (RB-3 historical snapshot, read-only); `tasks/ET-069-*` (supplementary); `adr/ADR-0012-*.md`; `tasks/RCR-007-*.md`; the current Requirements Catalog (`spec/04-requirements-catalog.md`, v1.24.0) and Traceability Matrix (`spec/governance/traceability-matrix.md`, GOV-008 section).

## 3. Consistency Check

| Check | Finding |
|---|---|
| Does any prior GOV cycle already discharge RB-3? | **No.** `git grep -n "RB-3"` re-run across every `tasks/GOV-*.md`, `tasks/IR-*.md`, and both live registries: every occurrence through GOV-024/IR-111 reads "Standing," "unchanged," or "advanced at source level only, not discharged." IR-107 §17 states directly: "RB-3 \| Standing, unreconciled \| Matches — no GOV cycle discharges or reconciles it." |
| Does GOV-016 itself invite this cycle? | **Yes** — Work Order §5, verbatim: "a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so." |
| Does IR-080 (independent review of GOV-016) find any defect in leaving RB-3 untouched? | **No** — §12: "No contradiction found... conservative direction — under-crediting rather than over-crediting." IR-080 does not itself authorize discharging RB-3; it only confirms GOV-016's own restraint was internally consistent. |
| Is ET-062 still byte-identical to its own reviewed state? | **Yes** — `git log --oneline -- tasks/ET-062-*` and `-- desktop_app.spec` show no commit past `fc8c47a4` touching either. |
| Is IR-075 still byte-identical to its own reviewed state? | **Yes** — `git log --oneline -- tasks/IR-075-*.md` shows only its own authoring commit `8231ee79`. |
| Is ET-063/IR-079 still byte-identical? | **Yes** — same check, commits `9894068d`/`1d1183a9` only. |

**No inconsistency found. Proceeding to disposition.**

## 4. RB-3 Disposition

Full reasoning in the Work Order §5–§15. Summary of the operative determination:

RB-3's own original text ("PyInstaller packaging" — Standing — "no packaging tool installed, no `[build-system]` in `pyproject.toml`") is read literally against ET-062's own evidence, independently reviewed by IR-075 with no Defect and no blocking Condition:

- PyInstaller `6.21.0` is installed (build-time, `.venv`-only), provenance independently re-verified against PyPI's own JSON API by IR-075 §2.
- `desktop_app.spec` exists, onedir semantics only, independently re-read and confirmed defect-free by IR-075 §3.
- A real onedir build succeeds — independently reproduced not once but four further times by ET-063's own two runs and IR-079's own two further runs, each producing a fresh, real `WAR Pro.exe` + `_internal/` bundle.
- The frozen artifact contains no unauthorized Repository resource (IR-075 §3, re-confirmed).

Every dimension of RB-3's own text is satisfied by real, independently-reviewed, reproduced evidence — not merely advanced at source level, and not resting on a single self-reported build. This is the same literal-satisfaction reasoning this Repository has applied four times before (RB-1/RB-5 — GOV-016; RB-8 — GOV-019; RB-6 — GOV-020; RB-7 — GOV-024), applied here to a fifth, textually distinct blocker on its own evidence.

```
RB-3: Discharged.
```

**Qualification (verbatim, to be carried into the Catalog/Matrix text):** RB-3's discharge covers PyInstaller onedir packaging-tool acquisition (provenance-verified), a working `.spec` producing a real onedir build, a real frozen artifact free of unauthorized Repository resources, and frozen resource resolution validated both by a real-bundle/monkeypatched-interpreter test (ET-062) and by a genuine OS-subprocess launch with GUI-readiness and filesystem confirmation (ET-063). It does **not** cover, and must not be read to cover: an installer, code signing, checksum publication (RB-4, Standing), SBOM completeness (RB-7 — separately Discharged by GOV-024), auto-update, any push/tag/GitHub Release/publication authorization (RB-11, Standing), Release Gate discharge (RB-9, Standing), or overall v0.3.0 release readiness.

## 5. RB-2 Boundary — deliberately not revisited

This cycle's own governing instruction scoped it to RB-3 only. RB-2 ("Desktop Shell/GUI/entry point/composition root," named for ET-058) is a textually and evidentially distinct blocker from RB-3, sharing only the same GOV-016 aside that named both as "arguably satisfiable." Discharging RB-2 would require an independent reconstruction of ET-058's own evidence chain (IR-059/IR-060) against RB-2's own text, which this cycle was not authorized to perform and does not attempt. **RB-2 remains exactly as previously recorded: Standing, advanced at source level only.**

## 6. Files Changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — one appended Revision History row (`v1.24.0 → v1.25.0`); metadata `Version`/`Last updated` updated |
| `spec/governance/traceability-matrix.md` | Modified — GOV-008 narrative paragraph appended; the trailing "every other Release Blocker... remains exactly as previously recorded" enumeration in the REQ-12201..12222 row's Status cell edited in place to move RB-3 into a "Discharged by GOV-025" clause, mirroring exactly how GOV-016/019/020/024 each recorded their own single-RB discharge |
| `tasks/GOV-025-...-work-order.md` | Created |
| `tasks/GOV-025-...-execution-record.md` | Created (this file) |

`git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports tasks/RCR-* tasks/RR-002-*` → empty, independently confirmed after every edit in this cycle. Every pre-existing ET/IR/GOV document remains byte-unmodified (`git status --short` never lists any of them as `M`).

## 7. Validation Commands and Results

```
git status --short
```
`M spec/04-requirements-catalog.md`, `M spec/governance/traceability-matrix.md`, `?? tasks/GOV-025-...-work-order.md`, `?? tasks/GOV-025-...-execution-record.md` (pre-commit), plus pre-existing `?? wheelhouse/`.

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
**557 passed, 7 skipped, 2 warnings** — **0 failed**. Note, disclosed honestly rather than silently carried forward: every prior cycle back through GOV-013 recorded exactly one pre-existing, disclosed failure (`tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, a stale hardcoded-literal comparison against the Catalog's `Version` field). Independently re-read at this cycle's own baseline: that test's body now compares two **immutable commit-object blob SHAs** (`ET_061_R1_PARENT` vs `ET_061_R1_COMMIT`) rather than the Repository's current HEAD, a form that keeps validating the same fact after every later Catalog/Matrix update instead of failing on each one — this change predates this cycle (`git log -- tests/test_desktop_app_shell_validation_workflow.py` shows no commit by this session) and is not something this cycle touched, authored, or is entitled to take credit for. **0 new failures relative to this cycle's own baseline; the historical failure is simply no longer present at HEAD, for reasons outside this cycle's scope.**

**No Requirement is added, withdrawn, renumbered, reworded, or promoted beyond §4.** REQ-12212 and REQ-12213 are read but not written to by this cycle.

## 8. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate passed | **Met** (§1) |
| 2 | RB-3 criterion reconstructed unambiguously | **Met** (Work Order §5) |
| 3 | ET-062 evidence independently re-verified | **Met** (Work Order §6) |
| 4 | IR-075 organization-independent authority valid | **Met** (Work Order §7) |
| 5 | IR-075 F-2 identified and correctly scoped out of RB-3's own criterion | **Met** (Work Order §5, §8) |
| 6 | ET-063/IR-079 corroborating evidence independently re-verified | **Met** (Work Order §9–§11) |
| 7 | No unresolved Defect/blocking Finding in the cited chain | **Met** (Work Order §7, §10) |
| 8 | No rebuild performed | **Met** (§7 — no PyInstaller invocation this cycle) |
| 9 | Qualification precise and bounded | **Met** (§4, Work Order §15) |
| 10 | Catalog/Matrix append-only | **Met** (§6) |
| 11 | No other RB/Requirement touched | **Met** (§5; §7 "no Requirement... promoted") |
| 12 | Release readiness remains Not Ready | **Met** (§9 below) |
| 13 | Commit boundary contains only authorized files | To be confirmed at commit time |

## 9. Release Readiness Preservation

`v0.3.0` remains **Not Ready**. `Release blocking: Yes` is retained verbatim in the Matrix Status cell. RB-4 (checksum published), RB-9 (Release Gate), RB-10 (REQ-12214/REQ-12216 not implemented), RB-11 (no push/tag/GitHub Release authorization), and RB-12 (pre-root failure surface not fully discharged) each independently remain sufficient standing blockers regardless of RB-3's own disposition. `tasks/RR-002-*.md`'s own sealed **Not Ready** Gate Decision (recorded 2026-08-07) is a historical snapshot and is not itself edited by this cycle.

## 10. Observations, Limitations, Judgment Calls

1. **Judgment call — applying literal-satisfaction discharge reasoning to a blocker an earlier cycle explicitly declined to touch.** GOV-016 left RB-3 untouched not because it doubted the evidence, but because reopening it exceeded that cycle's own ET-063-only authorization boundary (Work Order §5: "neither of which this cycle's authorized scope... extends to reopening"). This cycle's own governing instruction explicitly re-scopes to RB-3, which is the exact condition GOV-016 itself named as the only thing missing. This is disclosed as the operative judgment call, not a mechanical inevitability: a stricter reviewer could still hold that RB-3 deserved its own dedicated ET before any GOV cycle touched it, the way RB-1/RB-5 waited for ET-063 specifically. This cycle's own position, consistent with IR-080 §12's finding that RB-3 was left standing out of caution rather than doubt, and with RB-3's own criterion (§5 of the Work Order) requiring nothing beyond what ET-062 alone already demonstrated, is that no further ET is needed — RB-3, unlike RB-1, never required an OS-subprocess launch to satisfy its own text.
2. **No Stop Condition was triggered at any phase of this cycle.**
3. **This cycle does not claim v0.3.0 is release-ready.** (§9)
4. **A future organization-independent review of this GOV-025 cycle is recommended**, matching this Repository's own two-tier precedent for every substantive prior GOV cycle (GOV-014→IR-076, GOV-016→IR-080, GOV-019→IR-086 lineage, GOV-024→IR-111) — not performed here.

## 11. Final status

```
Complete — organization-independent review pending
```

## Traceability

GOV-025 (this record); GOV-025 Work Order (Authorized, unedited); trigger: GOV-016 Work Order §5; IR-058 §23 (RB-3 original definition, unmodified); ET-062 (Closed, `fc8c47a4`, unmodified); IR-074 (session-level, unmodified), IR-075 (organization-independent, `8231ee79`, unmodified) — RB-3's primary evidence; ET-063 (Closed, `9894068d`, unmodified); IR-078 (session-level, unmodified), IR-079 (organization-independent, `1d1183a9`, unmodified) — corroborating evidence; GOV-014 (Closed, unmodified); GOV-015 (unmodified); GOV-016 (unmodified) — trigger and RB-1/RB-5 discharge precedent; IR-080 (unmodified); GOV-017 (unmodified); IR-081 (unmodified); GOV-018 (unmodified); GOV-019 (unmodified) — RB-8 discharge precedent; GOV-020 (unmodified) — RB-6 discharge precedent; GOV-021 (unmodified); GOV-022 (unmodified); GOV-023 (unmodified); GOV-024 (unmodified) — RB-7 discharge precedent; IR-107, IR-109, IR-111 (unmodified); RR-002 (sealed, **not touched**); ADR-0012 (Accepted, unmodified) D4/D7/D12; RCR-007 (Approved, unmodified) REQ-12212/REQ-12213; DOC-004 **v1.24.0 → v1.25.0**; `spec/governance/traceability-matrix.md` (GOV-008, modified by this cycle); **RB-3 (Discharged, qualified, by this cycle)**; RB-1, RB-5 (Discharged by GOV-016/GOV-017, unchanged); RB-6 (Discharged by GOV-020, unchanged); RB-7 (Discharged by GOV-024, unchanged); RB-8 (Discharged by GOV-019, unchanged); RB-2, RB-4, RB-9, RB-10, RB-11, RB-12 (unchanged, standing/partially advanced); Security/SBOM, Release Candidate, checksum publication, code signing, push, tag, GitHub Release (**not started, not authorized, out of scope**); **IR-112** (session-level review of this cycle, produced next); a future organization-independent review of GOV-025 (explicitly deferred to a new session — not started, not scoped, not derived here).
