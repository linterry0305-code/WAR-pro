# ET-050 - Manual Research-Context Assembly Deferred Decision

| Field | Value |
|---|---|
| Status | Completed — governance decision only; ready for IR review |
| Work type | Scope/governance decision. No implementation, Contract, Schema, ADR, or Runtime work. |
| Date | 2026-07-26 |
| Authorization | User authorized "ET-050" for a governance decision (not implementation) on 2026-07-26, requesting an evaluation of formal Deferred status. |
| Baseline inspected | `HEAD`, `main`, `origin/main`, `v0.1.0^{}` all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |

## Objective

Determine, from the Repository's actual current state, whether ET-050 ("Optional usability — manual research-context assembly") is Must-Have for the v0.2.0 release, whether it can be formally recorded as **Deferred**, and whether doing so damages requirement traceability, the governance chain, or Release Readiness. This task does not implement, design, or authorize any manual research-context assembly capability.

## Evidence reviewed

| Evidence | Relevant content |
|---|---|
| `docs/war-pro-v0.2.0-requirements-and-architecture-plan.md`, Candidate capability groups | Candidate C "Manual research-context assembly" is rated **Should Have, after the repository boundary** — not Must Have. Only Candidate A (Read-only Knowledge Repository, with Candidate B folded in) is Must Have. |
| Same document, "Recommended v0.2 scope -> Should Have" | Lists manual research-context assembly as conditional: "only after its contract and non-duplication boundary are approved." That approval has not occurred. |
| Same document, Execution plan table, ET-050 row | "Add manual research-context assembly only if ET-049 shows a distinct non-duplicating boundary." Dependency: "ET-049 and Product Owner confirmation." |
| Same document, "Proposed requirement group" table (REQ-12101..12109) | Every proposed requirement ID concerns the read-only Knowledge Repository (Candidate A/B). No requirement ID was ever proposed for Candidate C. |
| `tasks/RCR-004-knowledge-repository-requirement-baseline-authorization.md`, "Candidate requirements requiring a decision" and "Non-goals" | Only REQ-12103 and REQ-12105 (repository selector and receipt) were escalated for decision. Non-goals explicitly exclude any requirement registration beyond the repository baseline. |
| `spec/governance/traceability-matrix.md` (GOV-001) | Contains no row, requirement range, or reference for Candidate C / ET-050 / "manual research-context assembly" (verified by direct search; no match). |
| `spec/04-requirements-catalog.md` (DOC-004) | Contains no ET-049/050/051/052 reference and no requirement ID for Candidate C (verified by direct search; no match). |
| `tasks/RR-001-v0.2.0-release-readiness-review.md`, "Remaining blockers" | Names ET-049, ET-051, and ET-052 as unstarted plan items. **Does not name ET-050.** |
| `tasks/ET-049-knowledge-repository-integration-scope-reconciliation-execution-record.md`; `tasks/IR-044-et-049-integration-scope-reconciliation-review.md` | ET-049 Closed 2026-07-26 — its Integration scope was already delivered inside ET-048. This resolves the "depends on ET-049" half of ET-050's stated dependency. |

## Decision

**Deferred.**

### Rationale

1. **Not Must-Have.** The v0.2.0 plan's own scoping table classifies manual research-context assembly as Should Have, conditioned on repository-boundary stability and a separately approved contract. The Must-Have v0.2.0 scope — the read-only Knowledge Repository under REQ-12101..12109 — is already implemented (ET-047 / ET-047-A / ET-047-B / ET-048), independently reviewed (IR-040 through IR-043-R1), and its Integration deliverable is separately closed (ET-049 / IR-044). Deferring ET-050 removes nothing from that Must-Have set.
2. **No requirement baseline exists to retract.** GOV-001 and DOC-004 were searched directly and contain no requirement ID, traceability row, or reference for Candidate C. RCR-004 explicitly limited its requested decision to the repository's own selector and receipt semantics and did not request registration of a manual-assembly requirement. There is no authorized, in-scope requirement for this deferral to unregister; it was never registered.
3. **The stated Product Owner-confirmation gate is satisfied by this decision, not bypassed.** The v0.2.0 plan makes ET-050 conditional on "Product Owner confirmation." The user, acting with the authority already exercised throughout this project to approve or withhold scope (Contract, Schema, ADR, Release Version changes all require the user's explicit authorization), has now evaluated that gate and elected not to proceed. Declining is a valid outcome of a confirmation gate; it is not a process shortcut.
4. **RR-001 already treats ET-050 as outside its blocking scope.** The current Not-Ready release-readiness review names only ET-049, ET-051, and ET-052 as blockers. This decision formalizes what RR-001's evidence already implied: ET-050 is not counted among the items standing between the current state and v0.2.0 Must-Have completion.
5. **No Contract, Schema, ADR, or Runtime change is required or made to reach this decision.** Deferring an unapproved, unregistered Should-Have candidate is itself a zero-technical-footprint action.

## Impact scope

| Area | Impact |
|---|---|
| Contract / Schema / ADR | None. Not touched; no manual-assembly contract was ever drafted or approved to withdraw. |
| Runtime / API | None. No code exists for this capability; none is added or removed. |
| Requirement baseline (DOC-004) / GOV-001 traceability | None. No entry existed for Candidate C; there is nothing to remove, mark pending, or reconcile. |
| `tasks/RR-001-v0.2.0-release-readiness-review.md` | Unaffected. Its Not Ready decision and its ET-049/ET-051/ET-052 blocker list already did not depend on ET-050; this record is consistent with it and does not require editing RR-001. |
| v0.2.0 Must-Have scope | Unaffected. Must-Have delivery (REQ-12101..12109) was already complete before this decision. |
| v0.2.0 execution-plan document (`docs/war-pro-v0.2.0-requirements-and-architecture-plan.md`) | Not edited. It remains the historical planning record as originally authored; this task file is the authoritative record of the later Deferred decision, consistent with how prior scope decisions (e.g. ET-042) were recorded without retroactively rewriting earlier planning documents. |

## Conditions for future reactivation

Manual research-context assembly may be reconsidered in a future version only if all of the following are separately satisfied; none is granted by this record:

1. An explicit, new Product Owner request to build it, made against the then-current release plan (v0.2.0 will already be released or superseded).
2. A dedicated RCR proposing normative requirement wording and IDs for the capability, following the GOV-003 requirement-change process, with its own Product Owner and Architecture Review approval — the same governance path already used for REQ-12101..12109.
3. An approved contract/schema for the manual-assembly receipt that is shown, per the v0.2.0 plan's own risk register, not to duplicate Research Record or Validation Report semantics, and not to let `war_pro/research` absorb repository responsibilities.
4. A fresh evaluation of whether the capability remains Should-Have or has become Must-Have for whatever release it targets, and a fresh Release Readiness assessment for that release.

## Explicitly out of scope for this decision

- Any Contract, Schema, or ADR change.
- Any Runtime change or new API.
- Any requirement registration in DOC-004 or GOV-001.
- ET-051 or ET-052 work of any kind.
- Commit, push, tag, or publication.

## Verification

| Check | Result |
|---|---|
| `HEAD` / `main` / `origin/main` / `v0.1.0^{}` alignment | Pass: `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Search `spec/governance/traceability-matrix.md` for ET-050 / Candidate-C references | No matches — confirms no traceability row exists to reconcile |
| Search `spec/04-requirements-catalog.md` for ET-050 / Candidate-C references | No matches — confirms no requirement ID exists to retract |
| `tasks/RR-001-v0.2.0-release-readiness-review.md` blocker list re-read | Confirmed: names only ET-049, ET-051, ET-052; not ET-050 |
| `git diff --check` | Pass |
| `git status` | This task file is the only new change introduced by ET-050 |
| Full regression | Not rerun. This is a documentation-only governance decision; it does not alter executable code, dependencies, schemas, tests, or test configuration. The IR-044 evidence (11 focused / 249 full regression, same day) remains the current, unstale test evidence. |

## IR Readiness and next step

ET-050 is ready for an IR review limited to the Deferred decision, its rationale, its zero-footprint impact scope, and confirmation that no Contract/Schema/ADR/Runtime/requirement change accompanied it. The recommended next work order is **IR-045 — ET-050 Deferred Decision Review**.
