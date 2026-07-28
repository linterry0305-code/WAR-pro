# ADR-0012 - Windows Desktop MVP Architecture (V1 Stack, Tkinter, PyInstaller onedir)

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-07-28 |
| Related work | GOV-008; RCR-007; Desktop App Architecture and Entry-point Discovery (session-provided discovery record, distinct from the pre-existing `ET-053` reservation — see Non-goals) |
| Amendment relationship | Additive only. Does not amend ADR-0008 (jsonschema runtime validation), ADR-0009/0010/0011 (Knowledge Repository), or any Contract/Schema/Runtime already Accepted. |

## Context

WAR Pro v0.2.0 is released (tag `v0.2.0`, commit `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`). A discovery pass found that the Repository contains two independent, non-interoperating implementations of the "Evidence/Decision/Committee/Report" concept:

- **V1 stack** — top-level `evidence/`, `decision/`, `committee/`, `reports/`. Hand-written (non-`jsonschema`) validators. The only stack actually wired end to end via `scripts/build_evidence_set.py` → `build_decision_brief.py` → `build_committee_report.py` → `build_morning_report.py`, and the only one documented in `README.md`.
- **Governed stack** — `war_pro/` (`data`, `evidence`, `knowledge`, `research`, `presentation`, `platform`). Contract/Schema-governed (partially — only 3 of its modules actually load `jsonschema`). Not called by any `scripts/*.py`. Its Knowledge Repository requires `war_pro/knowledge_repository/`, a data directory absent from this checkout; every call would currently return `KREP_MANIFEST_UNAVAILABLE`.

The four V1 CLI scripts contain no business logic — each is a thin `argparse` shell delegating entirely to a reusable engine class (`EvidencePipeline.run`, `DecisionEngine.evaluate`, `WuzhiReviewCommittee.review`, `MorningReportBuilder.build`), every one a pure function of Python objects with no disk/network I/O of its own. `war_pro/data/acquisition.py:ManualTwseSnapshotAcquirer.acquire` is the sole module in the Repository making a real network call (to `https://openapi.twse.com.tw/...`).

`pyproject.toml` declares an exact eight-package runtime dependency closure (`jsonschema==4.26.0` and its transitive pins), governed by ADR-0008 and RCR-001: "Adding, removing, or re-pinning any entry requires a new architecture decision." No GUI toolkit, web framework, or packaging tool is declared or imported anywhere in the current codebase.

## Decision

**D1 — Reuse basis.** The v0.3.0 Windows Desktop MVP reuses the **V1 stack exclusively** (`evidence/`, `decision/`, `committee/`, `reports/`) as its runtime engine base. The Governed stack (`war_pro/knowledge`, `war_pro/research`, `war_pro/data/acquisition.py`, `war_pro/presentation`, `war_pro/platform`) is **out of scope for v0.3.0** and must not be imported by any Desktop MVP code, except where a future, separately-authorized ADR approves specific shared infrastructure reuse.

*Reason V1, not Governed stack*: V1 is the only stack with an actual end-to-end path today, matching README's documented usage. The Governed stack is not wired to any script, and its one integration point with genuinely new capability (Knowledge Repository) has no data to serve in this checkout. Mixing the two stacks without a dedicated architecture decision would blur which validation/error model governs a given code path — exactly the risk this ADR exists to foreclose.

**D2 — Input mode.** The Desktop MVP accepts **Raw Records JSON only** and unconditionally executes the full four-stage V1 pipeline: `Raw Records → EvidencePipeline.run → Evidence Set → DecisionEngine.evaluate → Decision Brief → WuzhiReviewCommittee.review → Committee Report → MorningReportBuilder.build → Markdown Report`. The GUI provides no path to inject an Evidence Set, Decision Brief, or Committee Report directly, and no path to run a partial subset of the pipeline. All four intermediate artifacts are still written to the user-selected output directory automatically, for audit, without requiring the user to manage inter-stage file relationships.

*Reason*: this is a direct, explicit user decision (Decision 1), not a discovery-stage recommendation. It removes the ambiguity the discovery record flagged as a Blocking Question (whether "select or enter an Evidence Set/Decision Brief" meant accepting pre-built intermediate artifacts). Forcing the full pipeline also guarantees the four intermediate files are always internally consistent with each other (all derived from one Raw Records input in one run), which a "resume from an arbitrary intermediate file" mode could not guarantee without new cross-validation logic — logic this ADR does not authorize (see D-non-goals).

**D3 — GUI framework: Tkinter, not PySide6/PyQt/wxPython/Kivy/Electron/web framework/WebView.** Tkinter is Python's standard-library GUI toolkit.

*Reason*: `pyproject.toml`'s eight-package closure has been governed, since ADR-0008, by an explicit "exactly these eight packages" rule requiring a new architecture decision for any addition. PySide6 (or any of the rejected alternatives) would add dozens of new transitive runtime dependencies, extending the SBOM/offline-vulnerability-scan surface this project has invested significant governance effort in keeping small (see ET-032 through ET-041). Tkinter, being part of CPython's standard library, adds **zero new runtime package-closure entries** — the closure named in ADR-0008 remains exactly eight packages after this decision. The MVP's screen requirements (file selectors, one action button, a status/log area, a plain-text result summary, "open output folder/report") do not require rich in-app Markdown rendering, complex tables, or high-DPI theming; Tkinter's `ttk.Treeview` and `Text` widgets are sufficient for this explicitly minimal scope. This decision does not evaluate Tkinter as categorically superior to PySide6 in general — only as sufficient for this MVP's deliberately narrow scope, at materially lower governance cost.

**D4 — Packaging: PyInstaller onedir, not onefile.** The Desktop MVP is packaged with PyInstaller in `--onedir` mode, distributed as `WAR-Pro-v0.3.0-windows-x64.zip` containing `WAR Pro.exe` plus its required runtime files and packaged config resources.

*Reason*: onefile executables self-extract to a temporary directory on every launch, a behavior pattern that antivirus engines flag more often than an onedir folder distribution; onedir also makes the packaged file layout directly inspectable (for the offline security scan and SHA-256 checksum requirements below) without needing to unpack a self-extracting binary first.

**D5 — No code signing in v0.3.0.** The v0.3.0 binary is **not signed**. This is explicitly disclosed, not silently accepted:
- Release Notes/Declaration must state the binary is unsigned.
- Users must be told Windows SmartScreen may warn on first run ("Windows protected your PC" → "More info" → "Run anyway").
- A SHA-256 checksum of the release zip/executable must be published so a user can independently verify what they downloaded.
- A Windows 11 smoke test and an offline security/dependency scan of the new packaging-time dependencies must both be completed before release, regardless of signing status.
- Nothing in v0.3.0's release record may claim the binary is signed or has acquired SmartScreen reputation.

**D6 — No-network boundary.** The Desktop MVP's own code must not import or execute `war_pro.data.acquisition` (the Repository's only network-calling module) and must contain no other outbound network call. This is a structural, testable boundary (see REQ-12203/12204/12218), not a policy statement alone.

**D7 — Resource packaging and config resolution.** `config/`'s four files (`decision_weights.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`, `source_trust.yaml`) are Required-at-runtime resources and must be packaged with the onedir build. Resource resolution must not assume the process's current working directory or any `Path(__file__).resolve().parents[N]` computation that breaks once the code runs from a PyInstaller-frozen location; it must be resolvable both in a normal source checkout and under a frozen build (i.e., must account for PyInstaller's `sys._MEIPASS`/frozen-executable directory semantics). `schemas/`, `docs/`, `references/`, `spec/`, `adr/`, `tasks/`, `examples/`, and `templates/` are out of scope for v0.3.0 packaging (the V1 validators this MVP relies on do not load `jsonschema` schema files; see the Discovery record's Input/Output Contract Inventory).

**D8 — Output handling.** All exported artifacts (Evidence Set JSON, Decision Brief JSON, Committee Report JSON, Markdown Report) must be written only to a real, user-selected, writable directory — never to the PyInstaller temporary extraction path (which is read-only-in-intent packaged-resource space, not an output location, and is not guaranteed to persist after the process exits). Before overwriting an existing file at that location, the GUI must obtain explicit user confirmation.

**D9 — Fail-closed error presentation.** Every one of the four pipeline stages already raises a plain `ValueError` (or `OSError`) on invalid input, with no partial/degraded success path in any of the four engine classes (confirmed by direct source reading in the Discovery record). The Desktop MVP must not swallow, recover from, or paper over any such exception into an apparent success; it must stop the pipeline at the failing stage, present the exception's message readably, and must not proceed to write any output for stages after the failure.

**D10 — Threading / GUI freeze.** The four-stage pipeline call is potentially slow enough (file I/O, in-memory scoring across all committee reviewers) that running it on Tkinter's main/UI thread would freeze the window for the run's duration. The orchestration call must run off the Tk main thread (a worker thread, with results marshalled back to the UI thread for display), so the window remains responsive (repaint, allow cancellation-by-window-close) during a run. This ADR does not mandate a specific threading library beyond Python's standard `threading` module; it only requires that the UI thread is never blocked for the pipeline's duration.

**D11 — No unauthorized external process/URL launch.** The GUI must never open a web browser, external URL, or external executable without the user's explicit, in-the-moment action (e.g., a user-clicked "Open output folder" or "Open report" button may invoke the OS file-explorer/default-app association for that specific, just-produced file/folder; nothing may be opened automatically on startup or on a background timer).

**D12 — Binary asset release governance.** v0.3.0 is expected to be the first WAR Pro release to attach a binary asset to its GitHub Release (v0.1.0 and v0.2.0 both shipped with zero Release assets, independently confirmed in the v0.2.0 post-publication review). This requires a new Release Gate section (binary checksum publication, offline-scan evidence, signed-vs-unsigned disclosure, no auto-update claim) before any v0.3.0 tag/Release is created — this ADR requires that gate to exist; it does not itself define its exact checklist wording (left to the v0.3.0 Release Candidate work, per the Discovery record's Phase K sequencing).

## Alternatives

| Alternative | Decision | Reason |
|---|---|---|
| PySide6 + PyInstaller | Rejected for v0.3.0 | Adds dozens of new transitive runtime dependencies, breaking the eight-package exact closure and multiplying SBOM/offline-scan surface, for MVP screen requirements Tkinter already satisfies. |
| Web UI packaged locally (pywebview/local server) | Rejected for v0.3.0 | Adds a new dependency category (web framework/front-end assets) with its own supply-chain surface, for no MVP-scope benefit over Tkinter. |
| Integrate `war_pro/` alongside V1 in one MVP | Rejected | No architecture decision yet governs which validation/error model wins when the two stacks' outputs interact; `war_pro/knowledge`'s data directory is absent; this would silently expand v0.3.0 scope beyond the user-approved MVP. |
| Allow direct Evidence Set/Decision Brief input, skipping stages | Rejected for v0.3.0 | Explicit user Decision 1; also removes a class of intermediate-artifact-consistency bugs a "resume from arbitrary stage" mode would otherwise require new cross-validation to prevent. |
| PyInstaller onefile | Rejected for v0.3.0 | Higher antivirus false-positive rate; harder to inspect/checksum the packaged layout ahead of the offline security scan. |
| Code-sign v0.3.0 | Deferred, not rejected outright | No signing infrastructure/certificate decision has been made; v0.3.0 ships unsigned with explicit SmartScreen disclosure and a published checksum instead. |

## Consequences

This ADR authorizes registering REQ-12201..12222 (RCR-007) and creates a Requirements/Traceability baseline for the v0.3.0 Desktop MVP. **It does not itself authorize writing GUI code, installing Tkinter's PyInstaller tooling, creating `desktop_app/`, creating any `.spec` file, or building a binary** — those remain separately authorized implementation Work Orders per the Discovery record's Phase K sequence (Application Service Extraction, Resource Locator, Desktop Shell, Validation and Error Presentation, Report Preview and Export, PyInstaller Packaging, Windows Smoke Test, Security and SBOM, Release Candidate and Publication).

This ADR does not claim v0.3.0 integrates the v0.2.0 Knowledge Repository. It explicitly excludes that integration from scope (D1, D6).

## Non-goals

No Contract, Schema, Runtime, API, dependency, test, `pyproject.toml`, release, commit, push, tag, or `wheelhouse/` change is made by this ADR. This ADR does not create, rename, or reserve any `ET-0XX` execution ticket — in particular, it does not use or claim the identifier `ET-053`, which multiple existing Repository documents (`tasks/GOV-003-...md`, `tasks/IR-038-...md`, `tasks/IR-041-...md`, `tasks/RCR-004-...md`, `tasks/ADR-0009-acceptance-and-current-state-reconciliation.md`) already reserve, unfiled, for a distinct, unrelated "DOC-004 / GOV-001 Lifecycle-Status Reconciliation Decision." The session-provided Desktop App Architecture and Entry-point Discovery record referenced above is a separate artifact from that reservation and must not be conflated with it in any future filing; any future Desktop MVP implementation ticket should use `ET-054` or later.
