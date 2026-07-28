# RCR-007 - Windows Desktop MVP Requirement Baseline Authorization

| Field | Value |
|---|---|
| Status | Approved |
| Date | 2026-07-28 |
| Governing process | GOV-008 |
| Related decision | ADR-0012 (Accepted) |
| Related closed work | Desktop App Architecture and Entry-point Discovery (session-provided; see ADR-0012 Non-goals for the `ET-053` naming boundary) |
| Candidate requirements | REQ-12201..12222 |
| Future scope requested | None — this authorizes a requirement/catalog/traceability baseline only. It does not authorize `desktop_app/`, GUI code, PyInstaller installation, or a binary build. |

## Context and evidence

The discovery record found that (a) V1 stack (`evidence/`, `decision/`, `committee/`, `reports/`) is the only end-to-end-wired implementation matching README's documented usage, (b) all four V1 CLI scripts delegate 100% of business logic to pure, side-effect-free engine classes, (c) `war_pro/data/acquisition.py` is the Repository's sole network-calling module, and (d) no GUI/packaging dependency or code exists anywhere in the Repository today. The user then made four explicit, final architecture decisions (input mode, GUI framework, code-signing posture, packaging format), recorded in ADR-0012. This RCR authorizes registering the resulting requirement baseline.

| Evidence | Result |
|---|---|
| `pyproject.toml` (ADR-0008 / RCR-001 closure) | Exactly eight runtime packages, pinned; unaffected by this RCR since Tkinter is stdlib and PyInstaller is a build-time, not runtime, tool. |
| V1 engine source (`evidence/pipeline.py`, `decision/engine.py`, `committee/engine.py`, `reports/morning_report.py`) | Each primary method is a pure function of Python objects, raising only `ValueError`/`OSError`, with no disk write inside the engine itself. |
| `war_pro/data/acquisition.py:34,122-124` | Real `urllib.request.urlopen` call to a hardcoded TWSE endpoint — confirmed the one network side-effect in the Repository. |
| `war_pro/knowledge_repository/` | Confirmed absent from this checkout — Knowledge Repository is not reachable regardless of import decisions. |
| v0.2.0 post-publication review (IR-RL-007, session-provided) | v0.1.0 and v0.2.0 both shipped zero GitHub Release assets — confirms binary-asset publication is a new governance category for this Repository, not previously exercised. |

## Requirements authorized for registration

| ID | Requirement |
|---|---|
| REQ-12201 | The Desktop App SHALL use Tkinter (Python standard library) as its GUI toolkit; no other GUI toolkit or framework SHALL be added without a superseding architecture decision. |
| REQ-12202 | The Desktop App SHALL reuse the V1 stack (`evidence/`, `decision/`, `committee/`, `reports/`) exclusively as its runtime engine base; it SHALL NOT import any `war_pro/` module except where a future, separately-authorized ADR approves specific shared infrastructure. |
| REQ-12203 | The Desktop App SHALL NOT import or execute `war_pro.data.acquisition` in any code path. |
| REQ-12204 | The Desktop App SHALL execute with no outbound network call in any code path it owns. |
| REQ-12205 | The Desktop App SHALL accept Raw Records JSON as its only input format; it SHALL NOT accept a pre-built Evidence Set, Decision Brief, or Committee Report as a substitute starting point. |
| REQ-12206 | The Desktop App SHALL unconditionally execute the full four-stage pipeline (Evidence → Decision → Committee → Report) for every run; it SHALL NOT offer a path to skip or partially execute the sequence. |
| REQ-12207 | If any pipeline stage fails, the Desktop App SHALL halt the run at that stage and SHALL NOT produce or present a result for any subsequent stage as though it had succeeded. |
| REQ-12208 | The Desktop App SHALL present every failure as a human-readable message derived from the raised exception; it SHALL NOT suppress or silently discard a failure. |
| REQ-12209 | The Desktop App SHALL automatically write all four artifacts (Evidence Set JSON, Decision Brief JSON, Committee Report JSON, Morning Report Markdown) produced by a successful run to the user-selected output directory. |
| REQ-12210 | The Desktop App SHALL obtain explicit user confirmation before overwriting any existing file at its output location. |
| REQ-12211 | The Desktop App SHALL write every output only to a real, user-selected, writable directory; it SHALL NOT write output to a PyInstaller temporary extraction path. |
| REQ-12212 | The Desktop App SHALL be packaged using PyInstaller `--onedir` mode; it SHALL NOT be packaged using `--onefile` without a superseding architecture decision. |
| REQ-12213 | The Desktop App SHALL resolve packaged config resources (the four `config/*.yaml` files) correctly both in a source checkout and under a PyInstaller-frozen `--onedir` build. |
| REQ-12214 | The v0.3.0 release binary/zip SHALL be accompanied by a published SHA-256 checksum. |
| REQ-12215 | The v0.3.0 release binary SHALL complete a Windows 11 smoke test (launch, run, exit) before release. |
| REQ-12216 | The v0.3.0 release binary and any newly introduced packaging-time dependency SHALL complete an offline security/dependency review before release. |
| REQ-12217 | The v0.3.0 Release Notes/Declaration SHALL disclose that the binary is unsigned and that Windows SmartScreen may warn on first run; neither document SHALL claim the binary is signed or has acquired SmartScreen reputation. |
| REQ-12218 | v0.3.0 SHALL NOT include the Knowledge Repository, TWSE data acquisition, or any network-dependent feature; no v0.3.0 record SHALL claim integration with the v0.2.0 Knowledge Repository. |
| REQ-12219 | The Desktop App's presentation code SHALL NOT duplicate or reimplement Evidence, Decision, Committee, or Report business logic already present in the V1 stack. |
| REQ-12220 | The Desktop App SHALL have exactly one orchestration/application-service call site that sequences all four pipeline stages; no other code path SHALL independently re-sequence them. |
| REQ-12221 | The Desktop App SHALL NOT block its GUI thread for the duration of a pipeline run; it SHALL define and use an execution-thread model that keeps the window responsive during a run. |
| REQ-12222 | The Desktop App SHALL NOT open an external URL or launch an external program except as a direct, explicit result of the user's own in-the-moment action on a control the user just activated. |

## Impact and risks

| Boundary | Impact / constraint |
|---|---|
| `pyproject.toml` exact eight-package closure (ADR-0008/RCR-001) | Unchanged — Tkinter is stdlib; PyInstaller is a build-time tool, not a `[project.dependencies]` entry. This RCR does not amend ADR-0008's closure. |
| V1 stack (`evidence/`, `decision/`, `committee/`, `reports/`) | Unchanged — reused as-is, no engine/validator modification authorized. |
| `war_pro/` | Unchanged and untouched — explicitly out of scope (REQ-12202/12203/12218). |
| Release governance | New — a binary-asset Release Gate section must exist before any v0.3.0 tag/Release; not yet defined by this RCR (left to the Release Candidate work order per ADR-0012 Consequences). |

| Risk | Control |
|---|---|
| Desktop MVP silently grows to include `war_pro/` capability | REQ-12202/12203/12218; ADR-0012 D1/D6. |
| GUI reimplements a "second" decision/scoring rule | REQ-12219; ADR-0012 D9. |
| Frozen build cannot find `config/` | REQ-12213; ADR-0012 D7 — left as an implementation-time requirement, not solved by this RCR. |
| Output silently written to a non-persistent frozen temp path | REQ-12211; ADR-0012 D8. |
| Unsigned binary presented as though verified/safe | REQ-12217; ADR-0012 D5. |
| GUI freezes during a run, appearing hung | REQ-12221; ADR-0012 D10. |

## Non-goals

No implementation, Contract, Schema, Runtime, API, dependency, test, fixture, `pyproject.toml`, `desktop_app/`, GUI code, `.spec` file, binary, commit, push, tag, release, or `wheelhouse/` operation is authorized or performed by this RCR.

## Traceability

GOV-008; ADR-0012 (Accepted); DOC-004 v1.10.0; GOV-001 (Traceability Matrix); ADR-0008/RCR-001 (unchanged eight-package closure); v0.2.0 post-publication review (session-provided, referenced for the zero-Release-asset precedent).
