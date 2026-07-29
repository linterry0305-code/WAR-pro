# ET-056 - Desktop Resource Locator and Frozen Runtime Path Resolution (Work Order)

| Field | Value |
|---|---|
| Status | Executed — see ET-056 execution record |
| Date | 2026-07-29 |
| Prior work | ET-055 (Completed, commit `936a61db8e1efa43be42b0e78631070abcaea75a`); ET-054 (Completed, commit `d6035e19563235824708ae9fbd8be533981273eb`); ADR-0012 (Accepted); RCR-007 (Approved); GOV-008 (Finalized and Commit-Bound) |
| Baseline verified at start | Repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `936a61db8e1efa43be42b0e78631070abcaea75a`; Parent `d6035e19563235824708ae9fbd8be533981273eb`; `git status --short` = `?? wheelhouse/` only; `v0.2.0^{}` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 3 / behind 0 |
| Identifier check | `ET-056` unclaimed as a filed ticket at start (the only pre-existing occurrence is the "no ET-056" prohibition inside the ET-055 Work Order); `IR-050` unclaimed anywhere (highest existing citation was `IR-049`) |

## Purpose

Build the Resource Locator: the single component that answers "where does this packaged
resource live right now?" for the Desktop Runtime, so that no Desktop module needs its own
`Path(__file__).resolve().parents[N]` computation — the exact pattern ADR-0012 D7 names as
the thing that breaks once the code runs from a PyInstaller-frozen location (REQ-12213).

Target runtimes: source checkout, editable install, PyInstaller `--onedir` (support only —
no `.spec` file, no build), and any future frozen runtime that sets `sys.frozen`.

Scope of resolution: config paths (the four Required-at-runtime `config/*.yaml` files),
schema paths, template/other packaged-resource paths, and fail-closed validation of every
caller-supplied name.

## Authorized file scope

| File | Action |
|---|---|
| `desktop_app/resource_locator.py` | Create |
| `tests/test_desktop_app_resource_locator.py` | Create |
| `tasks/ET-056-desktop-resource-locator-work-order.md` | Create (this file) |
| `tasks/ET-056-desktop-resource-locator-execution-record.md` | Create |
| `tasks/IR-050-et-056-desktop-resource-locator-review.md` | Create |

No other file is authorized for creation or modification. In particular
`desktop_app/__init__.py`, `desktop_app/application/__init__.py`,
`desktop_app/application/analysis_service.py`, `desktop_app/application/export_service.py`,
the four `scripts/*.py` CLI scripts, every Runtime engine (`evidence/`, `decision/`,
`committee/`, `reports/`, `war_pro/`), `config/*`, `schemas/*`, `pyproject.toml`, and every
ADR-0012/RCR-007/IR-048/IR-049/GOV-008/Requirements-Catalog/Traceability-Matrix document
are out of scope for this Work Order and were not touched.

## Explicit prohibitions (restated from the governing instruction)

No GUI code; no `tkinter` import; no Desktop Shell; no Presentation layer; no `main.py`; no
`desktop_app/__main__.py`; no PyInstaller installation, `.spec` file, `build/`, `dist/`, or
executable; no modification of `AnalysisService`, `ExportService`, or any Runtime engine; no
new dependency; no `pyproject.toml` change; no network access; no entry into, read of, hash
of, modification of, staging of, or commit of `wheelhouse/`; no push; no tag; no GitHub
Release; no ET-057 Work Order.

## Scope boundary carried forward from ADR-0012 D7

ADR-0012 D7 places `schemas/`, `templates/`, `docs/`, `references/`, `spec/`, `adr/`,
`tasks/`, and `examples/` outside v0.3.0's *packaging* scope, while this Work Order requires
schema and template/resource path resolution. These are reconciled, not overridden: the
Locator resolves those categories when they are present and fails closed when they are
absent, and only the four `config/*.yaml` files are treated as Required-at-runtime. Nothing
here adds a directory to the packaging scope; that remains a future PyInstaller-packaging
Work Order's decision.

## Traceability

ET-056 (this Work Order); ET-055 (Completed); ET-054 (Completed); ADR-0012 D7/D8 (Accepted);
RCR-007 (Approved); GOV-008 (Finalized and Commit-Bound); REQ-12213 (primary), REQ-12211
(read-side support), REQ-12202/12203/12204/12212 (boundary constraints); IR-050 (Independent
Review).
