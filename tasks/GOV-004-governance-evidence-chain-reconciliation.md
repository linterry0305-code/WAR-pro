# GOV-004 - Governance Evidence Chain Reconciliation

## Document metadata

| Field | Value |
|---|---|
| Status | Complete ? establishes the next independent review boundary; grants no technical implementation authority |
| Date | 2026-07-24 |
| Scope | Reconcile the v0.2 Knowledge Repository governance evidence chain through the ET-047-A / IR-042-B gate |
| Baseline inspected | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Branch / upstream | `main` / `origin/main` |

## Purpose and method

This record reconciles Repository-resident evidence with explicit approvals recorded outside the Repository. It distinguishes evidence that exists, evidence with a lifecycle difference, and approval whose standalone Repository review file is absent.

No historical review is created, backdated, reconstructed, or represented as Repository-resident when it is not. An absent review file is an evidence boundary, not a reason to invent evidence.

## Reconciled authorization chain

| Stage | Repository evidence | Result and authorization interpretation |
|---|---|---|
| Discovery / requirements decision | `IR-039`; `RCR-004`; `ADR-0009`; RCR-004 decision package | Exists. ADR-0009 is Accepted and the bounded repository requirement/architecture baseline is authoritative. |
| Decision review / governance baseline | `IR-040`; `GOV-003`; `IR-041` | GOV-003 and IR-041 exist. IR-040 has no standalone file; IR-041 already records the external approval source as a Known Governance Boundary. |
| Initial Contract/Schema | `ET-047`; execution record; `IR-042` | ET-047 and its execution record exist. IR-042 has no standalone file, so the recorded external approval must not be described as a Repository review artifact. |
| Manifest materialization decision | `RCR-005`; `ADR-0010`; decision package | Exists. ADR-0010 is Accepted and is limited to location, constrained references, and digest semantics. |
| Manifest decision review | `IR-042-A` | No standalone file exists. The ADR-0010 acceptance record may cite external approval, but does not create the absent review artifact. |
| Manifest amendment | `ET-047-A`; execution record | Exists and is complete, ready for independent IR-042-B review. |
| Manifest amendment review | `IR-042-B` | No file exists; GOV-001, ADR-0010, and ET-047-A consistently state that it is pending. This is an open gate, not missing historical evidence. |
| Invalid-request decision | `RCR-006`; `ADR-0011`; decision package; `IR-042-C` | Exists. ADR-0011 remains Proposed; IR-042-C is Approved with authorization condition pending the open IR-042-B gate. |
| Proposed receipt amendment / runtime | `ET-047-B`; `ET-048`; preflight record | Both exist. ET-047-B is Proposed and ET-048 is Blocked; neither is authorized to execute. |

## Known Governance Boundaries

| Boundary | Classification | Current effect |
|---|---|---|
| `IR-040` has no standalone Repository file. | Repository lacks independent evidence. | Already disclosed by IR-041; does not invalidate observable requirements registration. |
| `IR-042` has no standalone Repository file. | Repository lacks independent evidence. | Future records must not imply that a Repository review file exists. |
| `IR-042-A` has no standalone Repository file. | Repository lacks independent evidence. | ADR-0010's acceptance record may cite external approval but cannot substitute for a retained review artifact. |
| `IR-042-B` has no standalone Repository file and is explicitly pending. | Required current review absent; not a historical-evidence gap. | Active blocker for ET-047-A closure, ADR-0011 acceptance, ET-047-B authorization, and ET-048 resumption. |

## ET-047-A / IR-042-B boundary decision

ET-047-A requires an independent IR-042-B after its Contract/Schema amendment. GOV-001 and ADR-0010 repeat that requirement and keep ET-048 blocked pending this review and a new preflight evaluation. The Repository contains no IR-042-B file and its live status is consistently **pending**.

The minimal repair is to perform a new, independently documented **IR-042-B ? ET-047-A Contract/Schema Amendment Review** now. It must review the presently retained ET-047-A amendment, RCR-005, ADR-0010, execution record, GOV-001, and Contract/Schema validation evidence; it must use its actual date and must not claim to reproduce an earlier absent review.

## Authorization outcome

The unresolved IR-042-B gate blocks:

1. ADR-0011 acceptance;
2. ET-047-B authorization or execution; and
3. ET-048 unblocking or resumption.

No technical amendment is required to resolve this governance gate. After a real IR-042-B decision is recorded, ADR-0011 may enter its separate acceptance procedure. ET-047-B must still complete its own execution and independent review before ET-048 can be reconsidered.

## Non-changes

- ADR-0011 remains Proposed.
- ET-047-B remains Proposed and is not authorized for execution.
- ET-048 remains Blocked.
- No Contract, Schema, Runtime, requirement, API, dependency, test, release, commit, push, tag, or publication action is performed.

## Verification

| Check | Result |
|---|---|
| Cross-reference existence | Pass for all Repository-resident artifacts named above. |
| Missing-review checks | Pass ? no files matching `IR-040`, `IR-042`, `IR-042-A`, or `IR-042-B` were found under `tasks/`; their absence is recorded, not repaired. |
| Governance consistency | Pass ? GOV-001, ADR-0010, ET-047-A, IR-042-C, ET-047-B, and ET-048 consistently keep IR-042-B and later implementation gates closed. |
| `git diff --check` | Pass. |
| Markdown trailing whitespace | Pass. |
