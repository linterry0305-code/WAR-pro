# Release Readiness Checklist

## Purpose and scope

This checklist is the reusable release gate for every WAR Pro version. It does not authorize a release by itself and does not replace the authoritative requirement, architecture, implementation, or review records. Complete it for the candidate version and retain the resulting evidence in that version's release-readiness record.

## Related governance records

- `spec/governance/traceability-matrix.md` is the authoritative requirement-to-implementation-and-review status record.
- `spec/governance/eds-001/traceability-standard.md` defines the required governed-artifact links and matrix update rule.
- `adr/ADR-INDEX.md` is the authoritative index for ADR lifecycle status; each ADR file is authoritative for its technical decision.
- The applicable ET execution record and IR review record are authoritative for implementation scope, verification evidence, and approval.
- The applicable version's release declaration, release notes, and release-readiness record are authoritative for that release's decision and publication evidence.

Do not duplicate technical decisions, requirement text, or test results here. Record the evidence location and mark each item only after the authoritative record supports it.

## A. Governance

- [ ] All in-scope ET records are Closed.
- [ ] All in-scope IR records are Approved, with no unresolved conditions.
- [ ] All in-scope ADRs are Accepted or otherwise have the lifecycle status required by the approved release plan.
- [ ] All in-scope RCR and GOV work is complete.
- [ ] The Traceability Matrix has no pending or blocked in-scope release item.
- [ ] No Known Governance Boundary blocks this release.

## B. Contract and Schema

- [ ] The release's contract version and compatibility commitment are fixed.
- [ ] The applicable request, response, receipt, and manifest schemas are fixed.
- [ ] JSON Schema Draft 2020-12 validation passes.
- [ ] Local cross-schema `$ref` validation passes.
- [ ] Runtime conformance evidence shows that produced outputs satisfy the applicable schemas.
- [ ] Any compatibility, rollback, or migration evidence required by the applicable contract is complete.

## C. Runtime

- [ ] Runtime behavior conforms to the approved contract, schemas, and ADRs.
- [ ] Required validation flows are reused or invoked at their approved boundary.
- [ ] Required receipts, error behavior, and privacy boundaries are verified.
- [ ] Fail-closed behavior is verified for required failure paths.
- [ ] No-network behavior is verified where required by the approved design.
- [ ] No unapproved API, dependency, or architecture change is included.

## D. Testing

- [ ] Focused tests for the release scope pass.
- [ ] Required integration tests pass.
- [ ] Schema conformance tests pass.
- [ ] Full regression passes in a reproducible environment.
- [ ] Test counts and outcomes in execution and review records match the retained evidence.

## E. Environment

- [ ] `pip check` passes.
- [ ] The supported Python version and required build or test environment are recorded.
- [ ] Any required clean-environment or offline-install verification passes.
- [ ] Security and dependency-freshness evidence is current enough for the approved release policy, with its evidence boundary recorded.

## F. Repository

- [ ] `git diff --check` passes.
- [ ] Repository status is reviewed and all included changes are intentional.
- [ ] Execution records, review records, ADR index entries, and Traceability Matrix entries are complete and consistent.
- [ ] Version metadata and documentation changes required by the release plan are complete.

## G. Release Package

- [ ] The release candidate identifies its version, target commit, and required artifacts.
- [ ] Release notes and the release declaration are complete when required by the release plan.
- [ ] No blocking issue, pending review, or pending governance item remains.
- [ ] The release-readiness record links the evidence for every applicable checklist item.

## H. Release Authorization

- [ ] The designated approver has recorded **Approved for Release**.
- [ ] The release commit is identified before tagging.
- [ ] The version tag matches the approved release version.
- [ ] Push and publication authority are explicitly granted before remote actions occur.
- [ ] The published release, tag, and remote branch are verified after publication when those operations are in scope.

## Gate decision

### Approved for Release

Record **Approved for Release** only when every applicable checklist item is complete, its authoritative evidence is retained, and no blocking governance, contract, runtime, testing, environment, repository, or release-package finding remains. This decision authorizes only the release actions explicitly approved for the candidate.

### Not Ready

Record **Not Ready** when any applicable item is incomplete, unsupported by evidence, inconsistent with an authoritative record, or blocked. Do not create a release commit, tag, push, or publication from that candidate. Return the work to the responsible ET, IR, ADR, RCR, or GOV process and re-run this gate after the blocking item is resolved.

## Checklist record

For each release candidate, retain a completed copy or release-readiness record containing:

- candidate version and target commit;
- date, reviewer, and approver;
- evidence links for applicable items;
- items marked not applicable and their rationale; and
- the final Gate Decision.
