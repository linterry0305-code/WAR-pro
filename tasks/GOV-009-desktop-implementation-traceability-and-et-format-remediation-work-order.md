# GOV-009 - Desktop Implementation Traceability and ET Format Remediation (Work Order)

| Field | Value |
|---|---|
| Status | Authorized — not executed. No remediation content has been applied by this document. |
| Date | 2026-07-29 |
| Governing process | `spec/governance/requirement-change-process.md`; EDS-001 (`EDS-ET-001`, `EDS-TRACE-001`, `EDS-IR-001`) |
| Raised by | IR-051 Conditions C1 and C2 (`tasks/IR-051-et-056-desktop-resource-locator-closure-review.md`, commit `f6f40c2c7ac2a8ddb3a902892d3945da12c49e54`) |
| Baseline at authoring | Repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `f6f40c2c7ac2a8ddb3a902892d3945da12c49e54`; Parent `e524ece55fdec6102fda14524bfa0553d60d54cb`; `git status --short` = `?? wheelhouse/` only; `v0.2.0^{}` = `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 5 / behind 0 |
| Identifier check | `GOV-009` unclaimed anywhere in the Repository at authoring (`git grep -n "GOV-009" HEAD` returned no hit; `GOV-001`..`GOV-008` are all cited). Next available IR for this work is `IR-052` (highest existing citation is `IR-051`). |

## 1. Background

Three commits have created and committed Desktop MVP implementation code:

| Commit | Work | Governance artifacts present |
|---|---|---|
| `d6035e19563235824708ae9fbd8be533981273eb` | ET-054 — `desktop_app/`, `AnalysisService`, its tests | **None** — no Work Order, no Execution Record, no Independent Review exists for ET-054 |
| `936a61db8e1efa43be42b0e78631070abcaea75a` | ET-055 — `ExportService`, its tests | Work Order, Execution Record, IR-049 |
| `e524ece55fdec6102fda14524bfa0553d60d54cb` | ET-056 — `ResourceLocator`, its tests | Work Order, Execution Record, IR-050, IR-051 |

Two governance records have not kept pace with those commits, and one process rule has drifted:

- **G-1 (C1).** `spec/governance/traceability-matrix.md:407` still records the `REQ-12201..12222` row as Object(s) *"Not yet created — no `desktop_app/`, GUI code, `.spec` file, or binary exists"*, Implementation *"Not started"*, Test *"Not started"*. `spec/04-requirements-catalog.md:56` still states the range is *"an authorized requirement baseline with implementation not started"*. Both statements are false at HEAD. `EDS-TRACE-001` requires the Traceability Matrix to be updated **before IR submission**; this did not happen for ET-054, ET-055, or ET-056.
- **G-2 (C2).** `EDS-ET-001` requires eleven fields in every ET. The ET-056 Work Order carries five (two only partially) and omits Definition of Done, Runtime Boundary, Backward Compatibility, Architecture Impact, Validation plan, and Regression plan; the ET-055 Work Order omits the same six. Comparison of `ET-047`, `ET-048`, `ET-049`, `ET-051`, `ET-052`, `GOV-008`, `ET-055`, and `ET-056` Work Orders shows **five different heading sets** — ET-047..ET-052 each retain an explicit *Acceptance criteria* section, which GOV-008/ET-055/ET-056 dropped. There is therefore no consistent, formalized successor format in the Repository.
- **G-3 (discovered while preparing this Work Order).** ET-054 has **no** governance artifact of any kind. This is a larger gap than G-2's format drift and must be recorded as an evidence boundary, not repaired by writing a retrospective Work Order as though one had existed — the method `GOV-004` established ("an absent review file is an evidence boundary, not a reason to invent evidence").

## 2. Objective

Bring the authoritative governance records into agreement with the committed repository state, and resolve the ET Work Order format drift, **without altering any committed implementation, test, review, or decision record**.

Specifically: satisfy IR-051 C1 and C2 so that (a) no governance document asserts a fact contradicted by HEAD, and (b) `EDS-ET-001` conformance for the Desktop series is either restored or explicitly and deliberately amended.

## 3. Architecture Boundary

Governance-document work only. No Contract, Schema, Runtime, API, interface, dependency, packaging, or product behaviour is created, changed, or authorized. This Work Order grants **no implementation authority** of any kind and does not authorize, prepare, or imply ET-057.

Out of bounds for this Work Order: `desktop_app/`, `evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`, `scripts/`, `config/`, `schemas/`, `tests/`, `pyproject.toml`, `wheelhouse/`, every ADR, and every already-committed ET/IR document (`ET-055`, `ET-056` Work Orders and Execution Records, `IR-049`, `IR-050`, `IR-051` — none may be edited, reworded, or amended).

## 4. Required Work

### C1 — Traceability and catalog reconciliation

`spec/governance/traceability-matrix.md`, row `REQ-12201..12222` (currently line 407) — replace the four false or stale cells:

| Column | Required content |
|---|---|
| Object(s) | `desktop_app/application/analysis_service.py` (ET-054); `desktop_app/application/export_service.py` (ET-055); `desktop_app/resource_locator.py` (ET-056) |
| Implementation | Component-level implementation of REQ-12213/12211's read side, REQ-12209/12210 and REQ-12220 delivered by commits `d6035e1`, `936a61d`, `e524ece`; GUI/Shell, packaging, and consumer integration **not** implemented |
| Test | `tests/test_desktop_app_analysis_service.py` (11), `tests/test_desktop_app_export_service.py` (17), `tests/test_desktop_app_resource_locator.py` (42 passed / 1 environment-skipped); full regression 319 passed, 1 skipped |
| Review | `IR-049` (ET-055), `IR-050` (ET-056), `IR-051` (ET-056 independent closure, Conditionally Approved); **ET-054 has no IR — record as an evidence boundary (G-3)**, do not invent one |
| Status | Partially implemented. Component work closed for ET-054/055/056; REQ-12213 **not** satisfied end to end (no production caller; `analysis_service.py:28` still derives its config root from `parents[2]`); REQ-12201/12205..12208/12212/12214..12217/12221/12222 not implemented; v0.3.0 release gates not met |

The section prose above that row (currently line ~403), which states *"no implementation, GUI code, packaging tool installation, or binary has been created"*, must be corrected in the same edit: no binary and no `.spec` exist, but implementation code does.

`spec/04-requirements-catalog.md`:

- Line 56 — the `REQ-12201..12222` constraint bullet must no longer read *"implementation not started"*. Replacement must distinguish four states explicitly: **Resource Locator component implemented; component tests passing; runtime consumer integration not complete; frozen end-to-end behaviour not demonstrated.** The equivalent distinction applies to the Application Service and Export Service.
- Line 8 — document version `1.10.0` → `1.11.0`, with a matching new revision-history row after line 82 describing this reconciliation.
- **Prohibited wording:** REQ-12213 must not be recorded as satisfied, complete, verified, or closed. Its accurate state is *partially implemented — capability delivered, consumer integration outstanding*.
- Lines 51, 54, 55 (REQ-11801.., REQ-12101.., REQ-12001.. bullets) are **out of scope** — they concern other ranges and were not assessed by IR-051.

### C2 — ET format drift resolution

Adopt **Option A (retrospective addendum)**; Option B (revising `EDS-ET-001`) is rejected on the evidence in §1 (no consistent successor format exists, so there is nothing coherent to standardise, and lowering the standard to match non-compliance is not an accepted reason). Required deliverable: one addendum covering ET-055 and ET-056 that supplies, from evidence already committed, the six omitted fields — Definition of Done, Runtime Boundary, Backward Compatibility, Architecture Impact, Validation plan, Regression plan.

The addendum SHALL:

- state plainly that it is a **retrospective governance correction**, authored after execution;
- **not** rewrite, reword, or replace either original Work Order, and **not** claim those Work Orders ever contained these fields;
- cite only evidence that already exists in the committed Execution Records, IR-049, IR-050, and IR-051 — no new test run is retro-fitted as though it had been planned;
- grant **no** new implementation authority and change **no** commit scope;
- record G-3 (ET-054's total absence of governance artifacts) as an evidence boundary in the `GOV-004` manner, explicitly **not** by authoring a backdated ET-054 Work Order, Execution Record, or IR;
- state which format ET-057 must use: the full eleven `EDS-ET-001` fields.

## 5. Deliverables

| File | Action |
|---|---|
| `spec/governance/traceability-matrix.md` | Update — `REQ-12201..12222` row and its section prose only |
| `spec/04-requirements-catalog.md` | Update — line-56 bullet, version, revision-history row only |
| `tasks/GOV-009-desktop-et-055-et-056-format-addendum.md` | Create — the C2 retrospective addendum |
| `tasks/GOV-009-desktop-implementation-traceability-and-et-format-remediation-execution-record.md` | Create |
| `tasks/IR-052-gov-009-traceability-and-format-remediation-review.md` | Create — independent review |

No other file may be created or modified. `tasks/GOV-009-...-work-order.md` (this file) is the sixth path in the eventual commit.

## 6. Definition of Done

1. No governance document at HEAD asserts that `desktop_app/` does not exist or that REQ-12201..12222 implementation has not started.
2. No governance document at HEAD records REQ-12213 as fully satisfied, verified, or closed.
3. The Traceability Matrix row carries implementation paths, test paths and counts, review identifiers, and an accurate partial-implementation status.
4. ET-054's missing governance artifacts are recorded as an evidence boundary, with no fabricated document.
5. The C2 addendum exists, supplies the six fields for ET-055 and ET-056 from committed evidence, and states the format required of ET-057.
6. No committed implementation, test, ADR, ET, or IR file is modified — verified by `git diff --name-status` showing changes confined to the five paths in §5 plus this Work Order.
7. IR-052 is produced by a reviewer separate from the executing role, and records whether C1 and C2 are discharged.

## 7. Runtime Boundary (EDS-RUNTIME-001)

| Capability | Status |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |

This Work Order's execution touches Markdown documents only; no executable code path is created or altered. Verification method: `git diff --name-status` confined to `spec/**.md` and `tasks/**.md`.

## 8. Backward Compatibility

No Contract, Schema, API, file format, CLI, or public Python surface changes. No consumer of the Repository can observe a behavioural difference. The only compatibility-relevant change is that governance documents stop asserting a state contradicted by HEAD — a correction of the record, not of behaviour. `DOC-004` version increments `1.10.0` → `1.11.0` per the catalog's own revision practice; no requirement is withdrawn, renumbered, or re-scoped.

## 9. Architecture Impact

None. No architecture decision is made, amended, or superseded; `ADR-0012` remains Accepted and unmodified; `RCR-007` remains Approved and unmodified. No new ADR or RCR is required, because recording the true implementation status of an already-authorized requirement range is a registry correction, not a decision. Should execution reveal that the correction cannot be expressed without changing a requirement's meaning or scope, execution SHALL stop and raise an RCR instead.

## 10. Validation plan

| Check | Method |
|---|---|
| No false statement remains | `git grep -n -E "implementation not started\|no \`desktop_app/\`\|Not yet created" spec/` over the two edited files returns no hit for the `REQ-12201..12222` context |
| REQ-12213 not overstated | Manual read of both edited passages plus a grep for `satisfied\|verified\|complete` in the REQ-12213 context |
| Cited paths exist | Each implementation and test path named in the new matrix row is opened and confirmed present at HEAD |
| Cited identifiers exist | `IR-049`, `IR-050`, `IR-051`, `ET-054`, `ET-055`, `ET-056`, commit SHAs re-resolved with `git cat-file -t` |
| No committed artifact modified | `git diff --name-status` limited to §5's paths; `git diff --stat` empty for `desktop_app/`, `tests/`, `adr/`, and all pre-existing `tasks/` files |
| Whitespace | `git diff --check` clean |
| ET-054 boundary honesty | Confirm no `tasks/ET-054-*` file was created |

## 11. Regression plan

Full `pytest` suite re-run after the documentation change, expected unchanged at **319 passed, 1 skipped, 2 pre-existing warnings**; `python -m pip check` expected `No broken requirements found.` A documentation-only change must not move either result — any movement is a stop-and-investigate condition, not a number to re-baseline.

## Explicit prohibitions

No implementation code, test, ADR, RCR, `EDS-ET-001` text, `pyproject.toml`, dependency, or committed ET/IR document may be modified. No backdated ET-054 artifact may be created. No `wheelhouse/` entry, read, hash, stage, or commit. No push, no tag, no GitHub Release. No ET-057 Work Order, and no preparation of one.

## Traceability

GOV-009 (this Work Order); IR-051 C1/C2 (Conditionally Approved); IR-050; IR-049; ET-056; ET-055; ET-054; GOV-008 (Complete); GOV-004 (evidence-boundary method precedent); GOV-003 (catalog/traceability update precedent, reviewed by IR-041); ET-041 evidence-correction addendum (retrospective-correction precedent); ADR-0012 (Accepted, unmodified); RCR-007 (Approved, unmodified); REQ-12201..12222, in particular REQ-12211, REQ-12213; EDS-ET-001, EDS-TRACE-001, EDS-IR-001, EDS-RUNTIME-001; IR-052 (planned independent review).
