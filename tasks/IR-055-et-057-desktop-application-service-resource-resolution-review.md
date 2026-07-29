# IR-055 - ET-057 Desktop Application Service Resource Resolution Review

| Field | Value |
|---|---|
| Status | Approved with Observation |
| Date | 2026-07-29 |
| Scope | Review of ET-057's change to `desktop_app/application/analysis_service.py`, its new integration test module, and the ET-057 Work Order and Execution Record |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, as the ET-057 implementation. Every claim below was re-verified against files, `git` output, and re-executed tests rather than accepted from the Execution Record — but this is **not** organizational independence and this document does not claim it. See "Independence limitation". |

## Independence limitation — read before relying on this review

| Claim | Actual status |
|---|---|
| Produced in a different working session from the ET-057 implementation | **No.** Same session. |
| Reviewer did not perform the implementation | **No.** The same agent edited `analysis_service.py`, wrote the tests, and wrote this review. |
| Evidence re-derived rather than inherited | **Yes.** Every number below was re-executed; every boundary check was re-run; the Work Order and Execution Record are treated as objects under review, not as sources. |
| Supplies organizational independence | **No.** An author does not become organizationally independent of their own work by writing a review of it. |

**A separate-party review (IR-056) is required if the project's governance demands organizational independence for product-code changes.** ET-057 touches product code, which is a stronger case for it than GOV-009's documentation-only change was. This is recorded as Observation **O-1** and deliberately **not** as a discharged control. The precedent is IR-052 (session-level) → IR-054 (organization-independent), which is the pattern that closed GOV-009.

## 1. Work Order authorization

| Check | Result |
|---|---|
| Identifier `ET-057` unclaimed before this work | **Pass** — no other `ET-057` document exists at HEAD; every prior occurrence is a prohibition or a forward-format rule |
| Eleven `EDS-ET-001` fields present | **Pass** — verified section by section against the Work Order's conformance map, not against the map alone |
| Work Order was authored as `Proposed — not authorized for execution` | **Pass** |
| Authorization source recorded and external | **Pass** — Execution Record §2 names the 2026-07-29 execution instruction as the authority and states the Work Order did not become self-authorizing |
| Work Order not rewritten to disguise prior authorization | **Pass** — `git diff` of the working tree against the untracked authored version shows exactly one changed line, the Status row, and that row itself states the document was authored as Proposed and authorized later and externally. No scope, deliverable, prohibition, acceptance criterion, or field was added, removed, widened, or reworded |
| Execution stayed within §6.1 | **Pass** — see §2 |

## 2. Commit scope

Verified against the staged index before commit; the resulting commit object must return exactly these five paths for `git diff-tree --no-commit-id --name-status -r HEAD`, with parent `6e8267ad7a99e47bb39dad7636a4519825e57d40`:

```
M	desktop_app/application/analysis_service.py
A	tasks/ET-057-desktop-application-service-resource-resolution-integration-execution-record.md
A	tasks/ET-057-desktop-application-service-resource-resolution-integration-work-order.md
A	tasks/IR-055-et-057-desktop-application-service-resource-resolution-review.md
A	tests/test_desktop_app_analysis_service_resource_resolution.py
```

| Exclusion | Verification | Result |
|---|---|---|
| `desktop_app/resource_locator.py` unmodified | absent from the diff | **Pass** |
| `desktop_app/application/export_service.py` unmodified | absent | **Pass** |
| Both `__init__.py` files unmodified | absent | **Pass** |
| V1 engines (`evidence/`, `decision/`, `committee/`, `reports/`) unmodified | absent | **Pass** |
| `scripts/`, `config/`, `schemas/`, `templates/`, `examples/` unmodified | absent | **Pass** |
| `pyproject.toml` unmodified | absent | **Pass** |
| ResourceLocator and ExportService tests unmodified | absent | **Pass** |
| `tests/test_desktop_app_analysis_service.py` unmodified | absent — §6.1 allowed modification only if an assertion were invalidated; none was | **Pass** |
| Requirements Catalog, Traceability Matrix, ADR, RCR, EDS unmodified | absent | **Pass** |
| No GUI, Shell, `main.py`, `__main__.py`, entry point, `.spec`, `build/`, `dist/`, or binary | absent from the diff and from the tree | **Pass** |
| No `ET-058` artifact | no such file exists | **Pass** |
| `wheelhouse/` | absent from the commit; still `?? wheelhouse/` | **Pass** |

The product change is **12 insertions, 3 deletions in one file** — the smallest change that discharges the objective.

## 3. Is `parents[2]` genuinely removed?

Re-run independently, not read from the Execution Record:

| Command | Result |
|---|---|
| `git grep -n "parents\[2\]" -- desktop_app` | no match |
| `git grep -n "_REPO_ROOT" -- desktop_app` | no match |
| `git grep -n "_DEFAULT_CONFIG_DIR" -- desktop_app` | no match |
| `git grep -n "parents\[" -- desktop_app` | only `resource_locator.py:69` (`_SOURCE_BASE_PATH`) and `resource_locator.py:5` (a docstring naming the pattern it exists to eliminate) |

Checked specifically for the failure mode the Work Order named — the same logic relocated rather than removed. The full diff was read: the two deleted lines are replaced by nothing, and no new constant, helper, property, or fallback branch reconstructs a repository root. **Genuinely removed, not moved.**

## 4. Is the Resource Locator the sole default resolver?

| Check | Result |
|---|---|
| Default path goes through `ResourceLocator().config_dir()` | **Pass** — the sole `else`-branch of `if config_dir is None` |
| No second frozen detection in `AnalysisService` | **Pass** — `git grep "_MEIPASS\|sys.frozen" -- desktop_app/application/analysis_service.py` returns nothing |
| No CWD use | **Pass** — `getcwd`, `Path.cwd`, `os.getcwd` all absent; behaviourally confirmed by the `monkeypatch.chdir` test |
| Locator candidate ordering not duplicated | **Pass** — `analysis_service.py` contains no candidate list, no `_internal`, no executable-directory logic |
| No second resource validation | **Pass** — the required-config check happens once, inside `config_dir()`; no existence check was added around the decision-config derivation |

Frozen detection now exists in exactly one module in the Repository.

## 5. Explicit injection priority

`if config_dir is None:` short-circuits before `ResourceLocator` is named, so an explicit directory constructs no Locator and reads no frozen-runtime attribute. Verified behaviourally by two tests, not by reading the source: one substitutes a `ResourceLocator` that raises on construction and asserts `AnalysisService(config_dir=…)` still succeeds; the other repeats that under a `sys.frozen` simulation with no valid resource root, where any frozen-attribute read on the injection path would have failed. **Pass.**

`decision_config_path` retains its existing precedence and derivation. The `__init__` signature is unchanged.

## 6. Fail-closed propagation

| Check | Result |
|---|---|
| `ResourceError` reaches the caller | **Pass** — `pytest.raises(ResourceError)` on construction under a frozen simulation with no qualifying root |
| Not swallowed, not converted to an empty config | **Pass** — construction raises; no `AnalysisService` instance is produced |
| Not re-wrapped in `AnalysisError` | **Pass** — asserted explicitly. Correct: `AnalysisError` carries an `AnalysisStage` and no stage has begun at construction |
| No new exception hierarchy invented | **Pass** — `ResourceError` is `ResourceLocator`'s pre-existing type; the diff adds no exception class |
| No fallback to a repository path | **Pass** — the raised message was asserted not to contain the Repository root |
| Not deferred into an opaque file-not-found later | **Pass** — the incomplete-config test shows the failure arrives at construction naming the missing file, instead of surfacing later as a `ValueError` from one of four separate engine loads |

## 7. Import-time side effects

The Execution Record's argument (a module-level import is a name binding, and `resource_locator`'s module level reads no frozen state) was not accepted on its own terms. The behavioural test was checked and re-run: `desktop_app` is purged from `sys.modules` under a frozen simulation with **no** resource root, and the module is re-imported. Were resolution at module level, that import would raise `ResourceError`; it does not. The test additionally asserts `_REPO_ROOT` and `_DEFAULT_CONFIG_DIR` are gone from the module namespace. **Pass.**

One residual, stated rather than glossed: importing `desktop_app.resource_locator` still evaluates its pre-existing module-level `_SOURCE_BASE_PATH = Path(__file__).resolve().parents[1]`, and `Path.resolve()` touches the filesystem. That behaviour pre-dates ET-057, lives in a module ET-057 was forbidden to modify, reads no process state, and cannot fail closed-shut. Recorded as Observation **O-2**, not a defect.

## 8. Source-mode compatibility

`_SOURCE_BASE_PATH` (`parents[1]` of `desktop_app/resource_locator.py`) and the deleted `_REPO_ROOT` (`parents[2]` of `desktop_app/application/analysis_service.py`) both resolve to the Repository root, so the resolved config directory is unchanged in a source checkout. Confirmed behaviourally: the loaded decision config equals the Repository's own file byte-for-byte after `monkeypatch.chdir` to an unrelated directory, and all 11 pre-existing `AnalysisService` tests plus all 17 `ExportService` tests — every one of which constructs `AnalysisService()` with no arguments — pass unchanged. **Pass.**

## 9. Frozen simulation integration

The test sets `sys.frozen` and `sys._MEIPASS` to a temporary root holding a complete config set with a marker injected into two files, then reads the marker back off `_decision_engine.config` and `_evidence_pipeline.source_scores`. That proves the resolved directory actually fed both engines, not merely that a method was called. A separate guard test asserts the source-tree config carries no marker, so a silent fallback could not counterfeit a pass. `sys.executable` is redirected to a directory with no `config/`, so the executable and `_internal/` candidates cannot accidentally qualify and mask the assertion. **Pass.**

**Limit, stated plainly:** this proves the resolution *logic* under a simulated frozen runtime. It does not prove that a real PyInstaller `--onedir` build packages `config/` where the Locator looks. No binary was built and none may be inferred.

## 10. Tests and regression

Re-executed in this review; nothing was modified to make anything pass.

| Suite | Functions | Cases | Passed | Skipped |
|---|---|---|---|---|
| `test_desktop_app_analysis_service.py` | 9 | 11 | 11 | 0 |
| `test_desktop_app_analysis_service_resource_resolution.py` | 9 | 16 | 16 | 0 |
| `test_desktop_app_export_service.py` | — | 17 | 17 | 0 |
| `test_desktop_app_resource_locator.py` | 35 | 43 | 42 | **1** |
| **Full suite** | — | **336** | **335** | **1** |

`python -m pip check` → `No broken requirements found.` `git diff --check` → exit 0.

Baseline delta: **319 → 335**, entirely by addition (+16). The pre-existing 319 all still pass; no failure, error, collection error, new skip, or new warning. Warnings remain the same two pre-existing `jsonschema.RefResolver` deprecations. The single skip is the pre-existing symlink-environment case at `tests/test_desktop_app_resource_locator.py:212`; it is **counted as skipped, not as passed**, and this review makes no claim it passed.

Test-quality check: the 16 new cases are 9 behavioural and 7 string-based. The string-based ones are a single parametrised static-boundary guard, disclosed as such in the Execution Record §5. They supplement rather than substitute for the behavioural proofs — every substantive claim (default resolution, injection precedence, frozen resolution, fail-closed, import inertness) has a behavioural test behind it. **Acceptable.**

## 11. REQ-12213 claim discipline

Every statement about REQ-12213 in the Work Order, the Execution Record, and the new tests was read individually. None records it as satisfied, verified, closed, or complete.

- The Work Order §2 states in terms that ET-057 "does not complete REQ-12213."
- The Execution Record §10 records consumer integration **implemented**, component integration **verified**, frozen binary end-to-end **still pending**, and REQ-12213 overall **not yet fully satisfied**.
- Neither document claims a binary, `.spec`, build, checksum, smoke test, security review, or disclosure exists — independently confirmed: none exists in the tree.
- No governance document was edited, so nothing in `spec/` was changed to overstate the state. The Requirements Catalog and Traceability Matrix now **understate** it; reconciling them is correctly deferred to a separate authorized GOV item and correctly forbidden inside ET-057. Recorded as Observation **O-3**.

**Pass.**

## 12. Commit-object verification

The commit's own SHA necessarily post-dates this document, so it is not quoted here. The claim made instead is falsifiable and re-derivable by anyone: at the resulting HEAD, `git show -s --format="%P"` must return `6e8267ad7a99e47bb39dad7636a4519825e57d40`, and `git diff-tree --no-commit-id --name-status -r HEAD` must return exactly the five paths in §2 — one `M` and four `A`. The staged index was verified to match that set before commit, with `git diff --cached --check` clean.

No amend, squash, or rebase of any existing commit. No push, no tag, no GitHub Release.

## 13. ET-058 status

**Not authorized, not scoped, not started.** No `ET-058` file exists; every occurrence of the identifier in the tree is a prohibition. The Work Order's §4 and §15 forbid creating one or preparing one, and none was created.

## 14. Findings

**Blocking findings:** None.

**Non-blocking observations:**

| ID | Observation |
|---|---|
| O-1 | **Independence limitation.** This review is session-level; the same agent implemented and reviewed. ET-057 changes product code, so a separate-party **IR-056** is the appropriate closure step if governance requires organizational independence. Both this document and the Execution Record say so rather than implying otherwise |
| O-2 | `resource_locator.py`'s module-level `_SOURCE_BASE_PATH` still calls `Path.resolve()` at import. Pre-existing, in a module ET-057 could not touch, reads no process state, and cannot fail closed-shut — but it is the one remaining import-time filesystem touch in the Desktop layer |
| O-3 | The Requirements Catalog (DOC-004 v1.11.0 clause (c)) and the Traceability Matrix `REQ-12201..12222` row now **understate** the implemented state. Correctly not fixed here; requires its own authorized GOV item before any record is presented as current, per `EDS-TRACE-001` |
| O-4 | The module docstring of `analysis_service.py` still says the Export Service is "not yet built", stale since ET-055 `936a61d`. The Work Order deliberately placed it out of scope to prevent opportunistic edits; it remains a documentation-hygiene item |
| O-5 | The Work Order's Status row was changed after authoring, from `Proposed — not authorized for execution` to `Executed`. This follows the ET-055/ET-056 convention and the new row discloses both states and the external authorization source — but the authored version exists only in this session's working tree, never as a committed object, so the pre-edit text is not independently recoverable from Repository history |

## 15. Decision

```
Approved with Observation
```

ET-057 removed the source-tree assumption entirely rather than relocating it, made the Resource Locator the single default resolver, preserved explicit injection with behavioural proof, failed closed without inventing an exception hierarchy, kept resolution out of import time, changed no product behaviour in a source checkout, and stayed inside its authorized file scope with a 12-line product diff. Regression is unchanged at the pre-existing 319 with 16 additions. No observation above is blocking.

## 16. Required follow-up

| ID | Item | Owner |
|---|---|---|
| F-1 | **IR-056** — organization-independent review of ET-057, if governance requires separate-party sign-off on product-code changes (O-1) | A separate reviewer |
| F-2 | **GOV item** — reconcile DOC-004 clause (c) and the Traceability Matrix `REQ-12201..12222` row with the post-ET-057 state (O-3). May also absorb IR-054's O-1/O-2/O-5/O-6 and this review's O-4 | A separate authorized GOV Work Order |
| F-3 | Frozen runtime end-to-end on a real PyInstaller `--onedir` build (RB-2) — still release-blocking | A future packaging ET, **not authorized here** |

## Traceability

IR-055 (this review); ET-057 (Work Order and Execution Record); ADR-0012 D7/D9 (Accepted, unmodified); RCR-007 (Approved, unmodified) REQ-12213; DOC-004 v1.11.0 clauses (c) and (d); `spec/governance/traceability-matrix.md` `REQ-12201..12222` row (unmodified); GOV-009 (Closed, IR-054) and its eleven-field forward rule; ET-054 (evidence boundary); ET-055 and its governance addendum; ET-056, IR-050, IR-051 (F-1, A-1) and its governance addendum; IR-052; IR-053; IR-054 (O-1..O-10, RB-1..RB-4); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
