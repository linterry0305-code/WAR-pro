# GOV-027 — RB-12 Governance Disposition — Execution Record

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-027-rb-12-pre-root-fatal-error-surface-governance-disposition-work-order.md` |
| Date | 2026-08-10 |
| Type | Governance reconciliation / release-blocker disposition (not engineering) |
| Discharges | RB-12 ("no GUI-visible fatal-error surface" / pre-root startup failure presentation), with qualification |
| Does not discharge | RB-4, RB-9, RB-10, RB-11 (all remain Standing); does not disturb RB-1, RB-2, RB-3, RB-5, RB-6, RB-7, RB-8 (already Discharged by prior cycles) |

## 1. Repository Reconstruction Gate

Performed fresh at authoring time:

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`
- Branch: `main`
- HEAD: `c982b8c1201337015df32b483c87d1eca64858fb` — "docs(ir-123): organization-independently review et-075 packaged windowed pre-root fatal dialog verification"
- Parent (single): `cbb38ce4dc1a4d32663574313a24d17329ad6c29`
- `origin/main`: `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `81` ahead; no push performed or intended
- Local tags: `v0.1.0`, `v0.2.0` — no `v0.3.0`. Remote tags (`git ls-remote --tags origin`): `v0.1.0`, `v0.2.0` only — no `v0.3.0`, no unexpected Release
- Working tree: clean except `wheelhouse/` (untracked) — pre-existing, unrelated dependency-wheel cache, not read, hashed, staged, or committed by this cycle
- `git diff` / `git diff --cached`: empty. `git diff --check`: exit 0, clean
- Highest document IDs before this cycle: `ET-075`, `GOV-026`, `IR-123`. No `GOV-027`, `IR-124`, or `ET-076` existed — confirmed via `ls tasks/` — no collision
- ET-073 artifact checksum re-confirmed unchanged against ET-074/IR-121's own recorded values by direct re-read of `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` and IR-123 §5's own independent fresh re-hash (this cycle performs no new re-hash of its own — not authorized, not needed, per Work Order §19 — and relies on IR-123's already-independent re-verification)

No unexplained drift, no staged content, no unexpected tag/Release/publication-state drift, no ID collision, no checksum mismatch found. Proceeding.

## 2. Documents Re-Read (Fresh, This Session)

`tasks/IR-060-...md` (full) · `tasks/ET-059-...-execution-record.md` · `tasks/IR-063-...md` · `tasks/IR-064-...md` · `tasks/RR-002-v0.3.0-release-readiness-review.md` (full) · `tasks/IR-107-...md` · `tasks/ET-072-...-work-order.md` · `tasks/ET-072-...-execution-record.md` (full) · `tasks/IR-116-...md` · `tasks/IR-117-...md` (full) · `tasks/ET-073-...-execution-record.md` (full) · `tasks/ET-074-...-execution-record.md` (full) · `tasks/ET-075-...-execution-record.md` (full) · `tasks/IR-122-...md` · `tasks/IR-123-...md` (full) · `spec/04-requirements-catalog.md` (Revision History, full) · `spec/governance/traceability-matrix.md` (GOV-008 section, full) · `adr/ADR-0012-...md` (Status, D3) · `tasks/RCR-007-...md` (Status, REQ-12214) · `tasks/GOV-024-...md`, `tasks/GOV-025-...md`, `tasks/GOV-026-...md` (precedent structure and current RB-1..RB-11 state).

No prior summary, prior Agent memory, or the governing chat instruction's own restated criterion/SHA/IDs was taken as authoritative without this fresh re-read; RB-12's criterion (§5 of the Work Order) is quoted verbatim from IR-060 itself, and every ET-072/ET-075 claim cited in the Work Order is checked directly against the primary Execution Record and its own organization-independent review, not against any prose summary supplied externally to this session.

## 3. Consistency Check

- RB-12's IR-060 §32 criterion matches ET-072's and ET-075's own stated purpose exactly: both explicitly frame their own scope around "the previously missing packaged/windowed verification required by RB-12" (ET-075 Execution Record §2, quoting ET-072 §21/IR-116 O-2/IR-117 O-2 verbatim).
- IR-117's and IR-123's independent re-derivations (source-code line reads, fresh test execution, fresh artifact re-hashing) directly reproduce the same conclusions ET-072's and ET-075's own Execution Records state — no reliance on either ET's own prose alone.
- No document between IR-060 (2026-07-30) and IR-123 (2026-08-10) ever formally amended RB-12's own IR-060 criterion; every intermediate cycle (ET-059, RR-002, ET-072) recorded RB-12 as "advanced," never "discharged" — this cycle's own disposition is the first to reach that conclusion, and it does so only after ET-075/IR-123 supplied the packaged-verification evidence every prior cycle explicitly identified as the remaining gap.
- No Catalog/Matrix material contradiction found — only the disclosed, safe-direction understatement (Work Order §13).

## 4. Disposition

**RB-12: Discharged, with Qualification.**

Per the Work Order §10 Criterion-to-Evidence Matrix, all seven literal elements reconstructed from RB-12's lineage (IR-060 → ET-059 → IR-063/IR-064 → RR-002 → ET-072 → IR-116/IR-117 → ET-075 → IR-122/IR-123) are independently confirmed Met, with no Defect and no blocking Condition in either of the two controlling organization-independent reviews (IR-117 for ET-072's source remediation; IR-123 for ET-075's packaged verification).

**Qualification, written into this record (identical to the Work Order §11–§12):**

> Pre-root fatal application/resource failures (i.e. a failure occurring inside `services_factory()`, strictly before `root_factory()` is called, while the GUI toolkit itself remains capable of constructing a temporary root) now receive a best-effort, GUI-visible presentation in the packaged, windowed (`console=False`), frozen v0.3.0 release-candidate runtime — independently verified twice, at the strong evidence tier, by real fault injection against a real OS subprocess (ET-075, IR-123). If the GUI bootstrap itself cannot initialize (a Tk/Tcl toolkit-level failure, distinct from a resource/service failure), the `stderr`/non-zero-exit-code fallback remains authoritative — verified at source level only (ET-072's own `bootstrap-failure-falls-back-to-stderr` test), not independently packaged-verified, because no packaged fault of that specific kind was exercised by ET-075. This qualification does **not** require automated `WM_CLOSE` dismissal behaviour of the presented dialog (§5 below). It does **not** imply all runtime failures anywhere in the application have a dialog. It does **not** imply Release Gate approval or release readiness of any kind.

This discharge covers only RB-12's own literal criterion as reconstructed at Work Order §5–§10. It does not cover, and must not be read to imply: the full Import→Analysis→Committee→Report→Preview→Export workflow (RB-1, separately Discharged); the packaging/build chain beyond what ET-073's rebuild and ET-075's packaged test exercised (RB-3, separately Discharged); checksum publication (RB-4, Standing); SBOM (RB-7, separately Discharged); offline security review (RB-6, separately Discharged); unsigned-binary disclosure (RB-8, separately Discharged); Release Gate discharge (RB-9, Standing); push/tag/GitHub Release authorization (RB-11, Standing); or overall v0.3.0 release readiness (RB-10, Standing; RR-002, sealed, Not Ready).

## 5. WM_CLOSE / taskkill Boundary (Confirmed)

Independently re-confirmed, mirroring Work Order §9: the dialog-dismissal-signal ambiguity IR-123 O-3/§16 discloses is an **irrelevant operational observation** to RB-12's own governing criterion, not a qualification-worthy limitation and not a remaining criterion gap. No document in RB-12's lineage ever states or implies a dismissal-mechanism requirement, and the exit code's authenticity (§16.B of IR-123) does not depend on isolating the exact dismissal signal — both faulted attempts' forced-kill fallback was never reached; the process's own `WaitForExit` on its own designed `EXIT_STARTUP_FAILED = 1` value succeeded first in both attempts.

## 6. Files Changed

| File | Change |
|---|---|
| `tasks/GOV-027-...-work-order.md` | Created |
| `tasks/GOV-027-...-execution-record.md` | Created (this file) |
| `tasks/IR-124-session-level-review-of-gov-027-rb-12-pre-root-fatal-error-surface-governance-disposition.md` | Created |
| `spec/04-requirements-catalog.md` | Modified — one appended Revision History row (1.26.0 → 1.27.0); metadata `Version`/`Last updated` updated |
| `spec/governance/traceability-matrix.md` | Modified — one clause appended to the end of the GOV-008 narrative paragraph; one clause appended to the end of the REQ-12201..12222 row's Status cell's RB-12 line |

No other file is touched. No `desktop_app/**`, test, `.spec`, or `pyproject.toml` change. No `tasks/RR-002-*`, ET-072, IR-116, IR-117, ET-073, IR-118, IR-119, ET-074, IR-120, IR-121, ET-075, IR-122, or IR-123 change.

## 7. Validation Commands

- `git diff --check` (post-edit): clean, exit 0.
- `pip check`: not run — this cycle performs no dependency, environment, or code change; not applicable to a documentation-only governance disposition (consistent with GOV-016/GOV-019/GOV-020/GOV-024/GOV-025/GOV-026 precedent, none of which re-ran `pip check` for a pure RB-disposition cycle).
- No binary tracked or mutated. No `v0.3.0` local or remote tag exists (re-confirmed at §1). No GitHub Release state checked via API (no network action taken, consistent with the Work Order's authorization boundary).
- Full pytest: not run — no source, test, or dependency file is touched by this cycle; governance-only precedent (GOV-025 §7, GOV-026 §7 applied the same reasoning).
- No binary tracked in this cycle's own two new `tasks/*.md` files, `spec/04-requirements-catalog.md`, or `spec/governance/traceability-matrix.md` — all plain text/Markdown, confirmed by `git status --short` before commit.

## 8. Acceptance Criteria Results

All twelve Acceptance Criteria from the Work Order §21 are satisfied: (1) criterion reconstructed verbatim, §5 of the Work Order; (2) ET-072 confirmed valid via IR-117 (no Defect, no blocking Condition), Work Order §7; (3) ET-075 confirmed valid via IR-123 (no Defect, no blocking Condition), Work Order §8; (4) real GUI visibility proven at the strong evidence tier, reproduced twice, Work Order §8/§10; (5) fail-closed sufficiently proven with exit-code authenticity addressed, Work Order §9/§10; (6) taskkill/dialog-close limitation shown not to leave a governing gap, §5 above; (7) root-initialization boundary honestly qualified, Work Order §12, §4 above; (8) Catalog/Matrix append-only, §6 above; (9) no Requirement status changed, §10 below; (10) only RB-12 changed, §10 below; (11) RR-002 untouched, §11 below; (12) release readiness preserved as blocked by RB-4/RB-9/RB-10/RB-11, §11 below.

## 9. Release Readiness Preservation

`tasks/RR-002-v0.3.0-release-readiness-review.md`'s own **Not Ready** Gate Decision (recorded 2026-08-07) is a sealed historical snapshot and is not itself edited by this cycle — it remains historically correct for its own date, per **IR-107**'s own independent confirmation. No `v0.3.0` tag exists locally or remotely. No push, no publication. **v0.3.0 remains not release-ready** — RB-4, RB-9, RB-10, and RB-11 each remain independently sufficient standing blockers even with RB-12 now discharged.

## 10. Other-RB and Requirement Preservation

Preserved exactly, unchanged by this cycle: RB-1 (Discharged, qualified, GOV-016/GOV-017); RB-2 (Discharged, qualified, GOV-026); RB-3 (Discharged, qualified, GOV-025); RB-4 (Standing); RB-5 (Discharged, GOV-016); RB-6 (Discharged, qualified, GOV-020); RB-7 (Discharged, qualified, GOV-024); RB-8 (Discharged, GOV-019); RB-9 (Standing); RB-10 (Standing, sole remaining constituent REQ-12214); RB-11 (Standing). Independently re-confirmed fresh this session directly from the Catalog Revision History (rows 1.18.0 through 1.26.0) and the Matrix GOV-008 narrative (GOV-016 through GOV-026 paragraphs) — not assumed from the governing prompt's own list. No Requirement ID (REQ-12201..12222 or any other) is added, withdrawn, renumbered, reworded, or has its recorded status changed by this cycle.

## 11. Observations / Judgment Calls Disclosed

1. **Judgment call — RB-12 discharge scope**: this cycle discharges RB-12 for the specific fault configuration ET-075 actually packaged-tested (a `services_factory()`-stage resource failure with the GUI toolkit itself available), while qualifying the narrower Tk/Tcl-toolkit-initialization-failure sub-case as source-level-verified only (§4 above, Work Order §12). A future organization-independent review of this GOV-027 cycle should weigh whether this two-tier qualification is drawn correctly, exactly as GOV-025's and GOV-026's own Execution Records recommended for their own central judgment calls.
2. **Judgment call — WM_CLOSE/taskkill immateriality**: this cycle independently re-derives, rather than merely adopting, IR-123 §16.A's conclusion that the dialog-dismissal-signal ambiguity does not bear on RB-12's own criterion. A future organization-independent reviewer should re-check this reasoning against RB-12's full lineage text directly, not against this record's own restatement.
3. This cycle's session-level review (IR-124) explicitly discloses it is not organizationally independent (§0 of IR-124). An organization-independent review of GOV-027 is recommended and left pending.

## 12. Final Status

```
Complete — organization-independent review pending
```

## Traceability

Work Order §1–§24 · IR-060 §31/§32/O-10 · ET-059 · IR-063 · IR-064 · RR-002 §5 · IR-107 · ET-072 · IR-116 · IR-117 · ET-073 · IR-118 · IR-119 · ET-074 · IR-120 · IR-121 · ET-075 · IR-122 · IR-123 · GOV-024/GOV-025/GOV-026 (precedent) · IR-124 (session-level review, this cycle) · `spec/04-requirements-catalog.md` · `spec/governance/traceability-matrix.md`
