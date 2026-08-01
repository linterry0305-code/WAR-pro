# GOV-014 — ET-062 and GOV-013 Closure Evidence

| Field | Value |
|---|---|
| Purpose | The commit-bound evidence record cited by GOV-014's Closure Registration of ET-062 and of GOV-013 itself. Contains no new finding — every claim below is a citation to already-committed, already-independently-reviewed evidence, re-derived and independently confirmed by IR-075 (ET-062) and IR-073 (GOV-013). |
| Date | 2026-08-01 |
| Cites | IR-075, ET-062 Execution Record, IR-074, IR-073, GOV-013 Execution Record |

## 1. Closure basis for ET-062

| Requirement | Evidence |
|---|---|
| Two-tier review completed | IR-074 (`tasks/IR-074-desktop-pyinstaller-packaging-and-frozen-resource-resolution-session-level-review.md`, session-level, tracked, committed in `fc8c47a4cb35ee8a7d388916bb9321b215f421c9` alongside ET-062's own Work Order/Execution Record) and IR-075 (`tasks/IR-075-organization-independent-review-of-et-062-desktop-pyinstaller-packaging.md`, organization-independent, committed `8231ee79b4ce838728bfc71e8e318de35f616fa0`, **Approved with Observation**) |
| Findings raised | IR-075 §9: **F-1** (Low, governance-process judgment call — single Work Order performed both acquisition and implementation rather than mirroring ET-032→033→034's three-step split; a defensible reading of ADR-0012's single-phase Phase K framing; non-blocking), **F-2** (Low, test-methodology disclosure gap — no test has yet launched the frozen `.exe` as its own OS subprocess; the gap is honestly disclosed and deferred to the future Windows 11 Smoke Test; non-blocking), **F-3** (Informational — the two pre-existing "no packaging artifact" tests were narrowed rather than left failing as a second baseline exception; both approaches legitimate; non-blocking) |
| Blocking status | **None** — IR-075 §9 verbatim: "No Defect, no Condition, and no finding rises to blocking." |
| Requirements evidence basis | IR-075 §10: REQ-12212 — "ET-062 supplies independently-verified engineering-implementation evidence ... sufficient for a future GOV cycle to advance the Catalog/Matrix wording from 'not implemented' to an 'implemented at source level / engineering-complete, release-unverified' framing." REQ-12213 — "narrowly [eligible]. The Catalog's existing ... wording may be reconciled to additionally cite ET-062's real-bundle config-resolution verification as newly-discharged evidence, while explicitly preserving 'binary end-to-end / Windows 11 Smoke Test pending' ... No broader advancement is supported." |
| Test evidence | **556 passed, 1 failed, 5 skipped, 2 warnings** — the one failure is the same known, pre-existing, disclosed `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` baseline node, byte-unmodified — independently re-executed by IR-075 §7, reproducing ET-062 Execution Record §13's figure exactly |
| Architecture boundary | IR-075 §6: `desktop_app/**` unmodified; `war_pro/` not imported/bundled; ADR-0008/RCR-001 eight-package closure unchanged; no new outbound network call in owned runtime code; Catalog/Matrix/ADR/RCR untouched by ET-062 itself — all independently re-confirmed, not accepted from ET-062's own prose |

**Closure verdict for ET-062: an organization-independent review (IR-075) found no Defect and no blocking Condition, and explicitly determined ET-062 "Eligible for Closure" (IR-075 §10). ET-062 is Closed by this record, citing IR-074 and IR-075.**

## 2. Closure basis for GOV-013

| Requirement | Evidence |
|---|---|
| Organization-independent governance review completed | IR-073 (`tasks/IR-073-organization-independent-review-of-gov-013-et-061-and-et-061-r1-reconciliation.md`), commit `fe2c7cf5545ffe01ce21633ad4a85e2a0aa00155`, **Approved with Observation** |
| Findings raised | IR-073 Findings: **G-1** (Low, documentation self-attribution inconsistency — the Catalog's "reconciled by GOV-012" phrase was left unbumped despite GOV-013's own REQ-12209/12210/12211 advancement; non-blocking, no factual claim wrong; **corrected by this GOV-014 cycle**, see `spec/04-requirements-catalog.md` v1.16.0 Constraints section), **G-2** (Informational, test-suite hygiene — the repository is not 100% green at GOV-013's HEAD for the disclosed, temporally-obsolete reason already named by GOV-013's own Execution Record §8; non-blocking, unresolved, not this cycle's scope) |
| Blocking status | **None** — IR-073 verbatim: "No Defect, no Condition, and no finding rises to blocking." |
| Closure Verification | IR-073 §"Closure Verification": "ET-061 Closure — Correct." / "ET-061-R1 Closure — Correct." / "Closure Evidence record — Correct and appropriately scoped." |
| Commit Scope Verification | IR-073 independently re-derived `git show 6121f96 --stat`: 10 files, matching GOV-013 Work Order §3's boundary and Definition of Done §6 exactly — no over-reach |
| Baseline Freeze Readiness | IR-073 verbatim: **"Ready for Freeze, with G-1 recommended as a trivial housekeeping fix before or alongside the next governance cycle."** Discharged by this GOV-014 cycle. |

**Closure verdict for GOV-013: an organization-independent governance review (IR-073) found no Defect and no blocking Condition, verified every closure claim GOV-013 made, and explicitly recommended Baseline Freeze Readiness. GOV-013 is Closed by this record, citing IR-073, discharging its prior "Complete — independent review pending" status.**

## 3. Build Tool Provenance Reconciliation

No new fact is derived here — this section reconciles, by citation only, the build-tool provenance evidence already independently established by ET-062's own Execution Record and independently re-verified by IR-075.

| Field | Value | Source |
|---|---|---|
| Tool | PyInstaller | ET-062 Execution Record §2 |
| Version | `6.21.0` | ET-062 Execution Record §2 — selected for documented PyPI-published Python 3.14 compatibility (`requires_python: <3.16,>=3.8`), not reflexive "latest," independently re-confirmed against fresh PyPI JSON metadata by IR-075 §2 |
| Install source | PyPI, `https://pypi.org/simple` — the same index the existing eight-package runtime closure is sourced from; no third-party mirror | ET-062 Execution Record §2 |
| Install method | `.venv\Scripts\python.exe -m pip install "pyinstaller==6.21.0"` — online, into the project's pre-existing, untracked `.venv` only | ET-062 Execution Record §2 |
| SHA-256 (wheel `pyinstaller-6.21.0-py3-none-win_amd64.whl`) | `7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7` | ET-062 Execution Record §2 (self-reported), **independently re-fetched from PyPI's own JSON API and confirmed byte-identical by IR-075 §2 (externally-checked provenance, not self-reported)** |
| Scope | **Build-time only.** PyInstaller and its five declared build-time dependencies (`pyinstaller-hooks-contrib`, `altgraph`, `pefile`, `pywin32-ctypes`, `setuptools`) are installed into `.venv` only — itself untracked and `.gitignore`d. | ET-062 Execution Record §2 |
| `pyproject.toml` impact | **None.** `pyinstaller` does not appear anywhere in `pyproject.toml`; the ADR-0008 / RCR-001 eight-package `[project.dependencies]` closure is byte-unmodified. Independently re-confirmed by this GOV-014 cycle's own validation (`grep -n pyinstaller pyproject.toml` → no match, re-run 2026-08-01) and previously by IR-075 §2/§6. | ET-062 Execution Record §10; IR-075 §2, §6; this record's own re-check (§4 below) |
| Runtime dependency closure | **Unchanged** — exactly eight packages, pinned, byte-identical to the ADR-0008 baseline. | ET-062 Execution Record §10; IR-075 §2 |
| Governance gate basis | ADR-0012 (Accepted) pre-authorizes PyInstaller `--onedir` as the architecturally required packaging mechanism and explicitly reserves *installation* for "a future, separately authorized implementation Work Order" (its Phase K sequence names "PyInstaller Packaging" as one single item, not a split acquisition/implementation pair) — independently re-verified as the correct reading by IR-075 §2, which found ET-062's Build-Tool Governance Gate resolution "correct on the merits, not merely internally consistent." | ADR-0012 Consequences; ET-062 Execution Record §1; IR-075 §2 |

**Reconciliation verdict: Build Tool Provenance is fully accounted for — version, source, install method, and SHA-256 are each independently, externally re-verified (IR-075 §2), the acquisition was build-time only, and the ADR-0008/RCR-001 runtime dependency closure is confirmed unchanged. No `pyproject.toml`, `wheelhouse/`, or runtime-dependency change occurred or is claimed.**

## 4. Independent re-check performed by this record

Limited to read-only sanity commands, re-run immediately before this record was authored, on 2026-08-01, in the pre-existing `.venv` — no package installed, upgraded, or removed:

| Check | Result |
|---|---|
| `git status --porcelain` (before GOV-014's own edits) | Exactly one entry: `?? wheelhouse/` — pre-existing, untracked |
| `git diff --check` | Clean, exit 0 |
| `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `grep -n pyinstaller pyproject.toml` | No match |

## 5. What this record does not do

- Does not re-derive any fact independently of IR-075 or IR-073 — this is a citation record, not a new review.
- Does not modify ET-062's Work Order/Execution Record, IR-074, IR-075, GOV-013's Work Order/Execution Record/Closure Evidence, or IR-073. All remain byte-identical.
- Does not promote any requirement beyond what IR-075 and the underlying Execution Record already evidenced.
- Does not authorize ET-063 or any new ET Work Order.
- Does not perform, claim, or substitute for a Windows 11 Smoke Test, SBOM, offline security review, or any Release Gate activity.
- Does not touch `desktop_app/**`, `tests/**`, `desktop_app.spec`, `adr/**`, `tasks/RCR-*`, or `pyproject.toml`.

## Traceability

ET-062 (Closed by this record) ← IR-074 (session-level) + IR-075 (organization-independent, `8231ee79`) is the ET-062 closure chain this record registers. GOV-013 (Closed by this record) ← IR-073 (organization-independent, `fe2c7cf5`) is the GOV-013 closure chain this record registers. GOV-014 Execution Record (this record's parent instrument) applies this evidence to the Requirements Catalog (DOC-004 v1.16.0) and Traceability Matrix (GOV-008 section).
