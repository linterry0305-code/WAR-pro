# ET-060 - Desktop MVP Scope Derivation and Repository Reconstruction (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-07-30 |
| Type | Architecture / Governance Planning Work — **no Runtime Development** |
| Roles exercised | Software Architect; Technical Lead; Architecture Reviewer; Governance Reviewer; Requirements & Traceability Auditor; Work Order Designer |
| Authorization source | This session's ET-060 execution instruction, not a pre-existing Repository-resident authorization (the same structural pattern IR-058/IR-060/IR-062/IR-064/IR-066 all recorded for GOV-008..GOV-012) |

## Phase A — Independent Re-verification

### A-1. Repository Baseline (re-derived, not copied)

| Check | Value |
|---|---|
| HEAD | `e6f9325bd14269ffef24925d19ed15576d432206` ("docs(ir-066): close gov-012 desktop mvp governance review") |
| Parent | `498131c5ccef7dc99bdd892068e3611363bba445` |
| Branch | `main` |
| Working tree | `git status --short` = `?? wheelhouse/` only |
| Tags | `v0.1.0`, `v0.2.0` — neither at HEAD |
| `origin/main` | `main` is ahead of `origin/main` by 19 commits, behind by 0 |

**Baseline verdict: Match against IR-066's recorded baseline, independently re-derived. IR-066 itself is now the tip commit, confirming it landed as HEAD as its own record claimed.**

### A-2. Latest ET / IR / GOV consistency

- Latest ET: **ET-059** ("Desktop Validation Workflow and Error Presentation"), commit `64e95472`, recorded **Closed** in both the Requirements Catalog (v1.14.0) and the Traceability Matrix (GOV-008 section), citing IR-063 (session-level) and IR-064 (organization-independent, `722af0b`).
- Latest GOV: **GOV-012** ("Post-ET-059 Requirements and Traceability Reconciliation"), recorded **Closed** by IR-066.
- Latest IR: **IR-066** ("Desktop MVP Governance Closure Review"), **organization-independent**, `Approved with Observation`, closing GOV-012 and stating "Desktop MVP Ready for ET-060 Planning: YES."
- Cross-check: Catalog v1.14.0 and Matrix GOV-008 section both independently confirmed to cite the same commits and review identifiers IR-066 itself cites. **All consistent.**

### A-3. GRG (Desktop MVP Governance Readiness Gate) re-verification

Re-executed independently, not accepted from IR-066's table:

| Dimension | Independently re-checked result |
|---|---|
| Repository | `git status --short` = `?? wheelhouse/` only; `git diff --name-only` (tracked files) = empty. Consistent. |
| Governance | GOV-008 through GOV-012 all recorded Closed in `spec/governance/traceability-matrix.md`. Consistent. |
| Requirements | Catalog is at v1.14.0, matching HEAD. Consistent. |
| Traceability | Matrix GOV-008 section matches Catalog wording and cites the same commits. Consistent. |
| Tests | Full regression re-executed this session: `.venv` pytest → **498 passed, 1 skipped, 2 warnings** — identical to the figure recorded by ET-059, GOV-012, and IR-066. |

**GRG verdict: `PASS`, independently re-confirmed.**

### A-4. Accepted ADRs and Architecture Boundary (re-read, restated)

ADR-0012 ("Windows Desktop MVP Architecture — V1 Stack, Tkinter, PyInstaller onedir"), Accepted, is the sole ADR governing the Desktop MVP. Re-read in full. Its binding boundary, restated independently:

- **D1**: Desktop MVP reuses the **V1 stack exclusively** (`evidence/`, `decision/`, `committee/`, `reports/`). `war_pro/` (Knowledge Repository, Research, Data acquisition, Presentation, Platform) is **out of scope** and must not be imported by any `desktop_app/` code.
- **D2**: Raw Records JSON input only; the full four-stage V1 pipeline runs unconditionally; no partial-pipeline or intermediate-artifact-injection path exists or may exist.
- **D3**: Tkinter only — the standard-library toolkit, chosen specifically to keep the ADR-0008 eight-package dependency closure unchanged.
- **D4**: PyInstaller `--onedir`, not `--onefile`.
- **D5**: No code signing in v0.3.0; SHA-256 checksum + SmartScreen disclosure required instead.
- **D6**: No-network boundary — `desktop_app/` must not import `war_pro.data.acquisition` or make any other outbound call.
- **D7**: Resource resolution must work both in a source checkout and under a frozen (`sys._MEIPASS`) build; no CWD- or `__file__`-relative assumption outside the sanctioned Resource Locator.
- **D8**: Output only to a real, user-selected, writable directory; explicit confirmation before overwrite.
- **D9**: Fail-closed — no swallowing/degrading any of the four stages' exceptions into an apparent success.
- **D10**: The pipeline call must run off the Tk main thread.
- **D11**: No unauthorized external URL/process launch — only explicit, in-the-moment user actions (e.g., "open output folder") may do so.
- **D12**: v0.3.0 requires a new binary-asset Release Gate before any tag/Release.
- **Non-goals**: ADR-0012 itself authorizes no GUI code, no `.spec` file, no binary. Implementation is separately authorized per its own disclosed **Phase K sequence**: *Application Service Extraction → Resource Locator → Desktop Shell → Validation and Error Presentation → Report Preview and Export → PyInstaller Packaging → Windows Smoke Test → Security and SBOM → Release Candidate and Publication.*

**Architecture Boundary confirmed unchanged since ADR-0012's acceptance; no amending or superseding ADR exists.**

### A-5. Desktop Runtime — actual completion (re-derived by direct source read, not by trusting prose)

`desktop_app/` file inventory (read directly):

```
desktop_app/__init__.py
desktop_app/__main__.py
desktop_app/resource_locator.py
desktop_app/application/__init__.py
desktop_app/application/analysis_service.py
desktop_app/application/export_service.py
desktop_app/shell/__init__.py
desktop_app/shell/composition.py
desktop_app/shell/main_window.py
desktop_app/shell/run_controller.py
```

Phase K sequence mapped against this inventory, independently:

| Phase K step | State |
|---|---|
| Application Service Extraction | **Present** (`application/analysis_service.py`) |
| Resource Locator | **Present** (`resource_locator.py`) |
| Desktop Shell | **Present** (`shell/main_window.py`, `shell/composition.py`, `__main__.py`) |
| Validation and Error Presentation | **Present** (`shell/run_controller.py`, extended `main_window.py`) |
| **Report Preview and Export** | **Absent as a workflow.** `application/export_service.py` exists and is instantiated in `shell/composition.py:82` (`ApplicationServices(analysis=AnalysisService(), export=ExportService())`), but a direct grep of `shell/run_controller.py` and `shell/main_window.py` finds **zero call sites** invoking any `ExportService` method. `main_window.py:10` and `:50` and `run_controller.py:12` contain their own source comments disclosing this: *"What it is still not: report preview or export interaction"* / *"Report preview and export... [not yet]"* / *"It constructs no `ExportService` call... export [not wired]."* |
| PyInstaller Packaging | **Absent.** No `.spec` file anywhere in the Repository (`find . -iname "*.spec"` empty); no `dist/` directory; PyInstaller is not in `pyproject.toml`'s dependency closure (still exactly the ADR-0008 eight packages, independently re-read). |
| Windows Smoke Test | **Absent** — no binary exists to smoke-test. |
| Security and SBOM | **Absent** for any packaging-time dependency (none exist yet); the existing offline-scan governance (ET-032..ET-041) covers the eight-package closure only, not a not-yet-existing PyInstaller/packaging surface. |
| Release Candidate and Publication | **Absent.** |

**Independently confirmed conclusion: Desktop Runtime is complete through "Validation and Error Presentation." "Report Preview and Export" is the first Phase K step with no implementation — `ExportService` is wired into the composition root but called by nothing.** This matches the Catalog's and Matrix's own disclosed wording ("no complete user workflow, report preview interaction, or export interaction UI exists") and is independently confirmed by source, not merely re-read from prose.

### A-6. Requirements Catalog — independent classification

REQ-12201..12222 (single registered range, RCR-007 / ADR-0012), re-read from `spec/04-requirements-catalog.md` v1.14.0 directly:

| Class | Requirements |
|---|---|
| **Implemented at source level** (not release/binary verified) | REQ-12201 (Tkinter-only), REQ-12202 (V1 stack exclusivity), REQ-12203 (no `war_pro.data.acquisition`), REQ-12204 (no other network call), REQ-12219 (single orchestration call site), REQ-12220, REQ-12222 (no unauthorized external URL/process launch) |
| **Partially advanced / partially implemented** | REQ-12205 (source-selection seam), REQ-12206 (user-triggered full pipeline), REQ-12207 (fail-closed halt), REQ-12208 (readable error presentation), REQ-12213 (frozen resource resolution verified only by `sys.frozen`/`sys._MEIPASS` simulation — no real binary), REQ-12221 (real background thread, non-blocking, but **no window-close cancellation**) |
| **Preserved prohibition (test-guarded, not a product capability)** | REQ-12218 (no Knowledge Repository/TWSE/network claim) |
| **Not implemented** | REQ-12210's user-confirmation surface (overwrite confirmation UI), REQ-12212, REQ-12214..12217 (SHA-256 checksum, Windows 11 smoke test, offline security review, unsigned-binary/SmartScreen disclosure, and the associated Release Gate) |

Independently cross-checked against A-5's source-level findings: the "Not implemented" set matches exactly the Phase K steps found absent in A-5 (Report Preview/Export's confirmation-and-output-interaction requirements, plus every packaging/release-adjacent requirement). **No discrepancy found between the Catalog's classification and this session's independent source read.**

### A-7. Traceability Matrix consistency

`spec/governance/traceability-matrix.md`'s GOV-008 section (single row, REQ-12201..12222) independently re-read: cites the same commits (`d6035e1`, `936a61d`, `e524ece`, `eece362`, `fd03b4e8`, `64e95472`) as the Catalog and as this Execution Record's own A-5/A-6 findings; cites the same test module names and counts re-executed in A-3 (498 passed, 1 skipped, 2 warnings); cites IR-048 through IR-064 by identifier, matching the ET/GOV/IR chain independently traced in A-2. **Repository ↔ Requirements ↔ Tests ↔ Reviews confirmed mutually consistent.**

## Desktop MVP — Current State Summary (independently reconstructed)

The Desktop MVP has completed, at source level only, the first four of Phase K's nine steps (Application Service Extraction, Resource Locator, Desktop Shell, Validation and Error Presentation). It has **not** started: wiring the already-built `ExportService` into any user-facing workflow, report preview, PyInstaller packaging, the Windows smoke test, security/SBOM evidence for packaging-time dependencies, or release candidate work. No binary has ever been built. No release-blocking item (RB-1..RB-12) is discharged.

## Recommended Next Engineering Scope — Reasoning

The next unstarted Phase K step, in ADR-0012's own disclosed sequence, is **Report Preview and Export**. This is independently confirmed, not merely inferred from the ADR's ordering: `ExportService` (ET-055) is fully implemented and already instantiated in the composition root, but is called from **no** production code path — the single missing link is wiring it (and a result/report preview surface) into the Shell's post-analysis flow. This is the same shape of gap ET-057 closed for `AnalysisService`/`ResourceLocator` integration one phase earlier. Recommending this step **does not diverge** from IR-066's own forward-looking expectation (IR-066 §10 said only that ET-060 *planning* was ready to begin, naming no specific successor scope; GOV-012 §9's own list of "not implemented" requirements — REQ-12210's confirmation surface, REQ-12212, REQ-12214..12217 — already pointed at this same area). **No divergence from prior expectation; this session's independent derivation confirms it.**

## ET-060 Scope (proposal, for a future ET-061 Work Order)

### 1. Scope

Implement the **Report Preview and Export** workflow: wire the existing `ExportService` into the Desktop Shell's post-analysis flow so a completed, successful analysis run (a) presents a readable preview/summary of the produced Markdown Report inside the Shell, (b) obtains explicit user confirmation before overwriting any existing file at the user-selected output location (ADR-0012 D8), and (c) provides an explicit, user-clicked "open output folder" / "open report" action (ADR-0012 D11) — with no automatic or startup-time launch of any external process or URL.

### 2. Architecture Boundary

Governed entirely by the already-Accepted ADR-0012; no new ADR is anticipated. Must continue to: reuse only the V1 stack and its existing `ExportService`/`AnalysisService`; add no new GUI toolkit, packaging tool, or dependency (the ADR-0008 eight-package closure stays unchanged); construct no second `ResourceLocator` or `ExportService` instance outside the existing composition root; keep the pipeline call off the Tk main thread (already satisfied by ET-059's threading model — no regression permitted); not import or call `war_pro.*` anywhere.

### 3. Affected Components

`desktop_app/shell/run_controller.py`, `desktop_app/shell/main_window.py`, `desktop_app/shell/composition.py` (wiring only — `ExportService` itself, `analysis_service.py`, and `resource_locator.py` are not expected to require change). New Desktop test module(s) analogous to `tests/test_desktop_app_shell_validation_workflow.py`.

### 4. Requirements

Advances REQ-12209 and REQ-12211 (already-implemented write-side mechanics get a real caller), discharges REQ-12210's outstanding user-confirmation surface, and is expected to advance REQ-12212. Does **not** touch REQ-12213..12217 (packaging/release) or REQ-12201..12208/12218..12222 (already implemented or advanced by prior ETs) beyond whatever incidental regression-guard re-verification the new tests provide.

### 5. Acceptance Criteria

- `ExportService` is called from at least one production code path in `desktop_app/shell/`, triggered only by explicit user action after a successful analysis run.
- An overwrite-confirmation dialog gates any write that would replace an existing file, with a user-cancel path that performs no write.
- A report preview surface exists in the Shell showing the produced Markdown Report's content (or a truthful summary of it) without requiring the user to open the output folder manually.
- An explicit "open output folder"/"open report" action exists, invoked only on direct user click — no automatic or timer-based external launch (regression-tested against ADR-0012 D11, mirroring the existing external-launch prohibition tests).
- New/extended focused tests pass; full regression suite passes with no reduction in prior pass counts.
- No new runtime dependency; `pyproject.toml`'s eight-package closure unchanged.
- No `war_pro.*` import introduced.

### 6. Out of Scope

PyInstaller `.spec` authoring, packaging, or any binary build; Windows 11 smoke testing; SHA-256 checksum or offline security/SBOM evidence for packaging-time dependencies; code signing; the v0.3.0 Release Gate itself; any `war_pro/` capability; any change to the V1 pipeline engine classes (`EvidencePipeline`, `DecisionEngine`, `WuzhiReviewCommittee`, `MorningReportBuilder`); any Requirements Catalog or Traceability Matrix edit beyond the routine post-ET reconciliation pattern (GOV-009..GOV-012) expected to follow such a future ET's own closure.

### 7. Risk

- **Threading/marshalling risk**: export/preview work triggered post-analysis must respect the existing `after_scheduler` marshalling seam (ET-059) — a naive implementation could mutate a Tkinter widget from the background thread, reintroducing the exact class of bug ET-059's threading model was built to prevent.
- **Scope-creep risk**: "report preview" could be read as requiring rich Markdown rendering; ADR-0012 D3's own reasoning (Tkinter's `Text`/`ttk.Treeview` sufficiency, no rich-rendering requirement) should bound this to plain-text/`Text`-widget presentation, not a new rendering dependency.
- **D11 regression risk**: an "open output folder" action is a legitimate, explicit user action under D11, but must not be implemented as a background/automatic convenience (e.g., "auto-open after every run"), which would violate the no-unauthorized-launch boundary this project has tested for since ET-058/ET-059.
- **Governance-cycle risk**: as with ET-054 through ET-059, this future ET will likely require its own post-ET GOV reconciliation (a "GOV-013") and two-tier IR review before the Catalog/Matrix may claim it Closed — this is expected, not a new risk, but should be budgeted for in any successor Work Order's own Definition of Done.

### 8. Suggested Successor ET

**ET-061 — Desktop Report Preview and Export Workflow.** Not created, scoped-only, per this Work Order's own boundary. A future, separately authorized Work Order should adopt exactly this section's Scope/Boundary/Components/Requirements/Acceptance-Criteria/Out-of-Scope/Risk framing as its starting point, subject to its own independent baseline re-verification at authoring time (the Repository will have advanced between this document and that one).

## Verification

| Check | Result |
|---|---|
| `git diff --name-only -- desktop_app tests adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md pyproject.toml` | Empty |
| Full regression suite (read-only sanity check, not new evidence) | 498 passed, 1 skipped, 2 warnings — unchanged |
| `ET-061` artifact created | None |
| Product code / test / ADR / Requirements / Matrix modification | None performed |

## Final status

```
Complete — independent review pending
```

## Traceability

ET-060 (this record); ET-060 Work Order (this session); trigger: IR-066 §10; GOV-012 (Closed, IR-066); ET-059 (Closed, `64e95472`, IR-063, IR-064); ADR-0012 (Accepted); ADR-0008 (Accepted, eight-package closure, unchanged); DOC-004 **v1.14.0** (read, not modified); `spec/governance/traceability-matrix.md` (GOV-001, GOV-008 section — read, not modified); ET-045 — the precedent planning-only-ET pattern this follows; IR-067 (required for this record's own review — session-level, produced next); ET-061 (**not authorized, not created — scope proposal only**).
