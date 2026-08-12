# ET-086 — Fresh v0.3.0 Release-Preparation Retry with New Candidate C2 (Work Order)

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Authorized baseline | `main` at `aa66db3fac0a5b336a8b96c4fca980ea8b6029c7` |
| Authorization basis | IR-142 approved ET-085's bounded non-reproduction finding and recommended a fresh, separately authorized C2 retry |
| Scope | Local release-preparation evidence only; no release readiness, external action, or historical rewrite |

## Objective

Create a fresh, auditable v0.3.0 release-preparation evidence chain from a new immutable candidate-build commit C2. Build, validate, scan, and document a new artifact from exactly C2 while preserving ET-083 as **Aborted — release-preparation objective incomplete** and preserving `C = 9eecda3896528c8c878d922cbc66b6cad4a2c8e8` plus its ZIP as quarantined historical/diagnostic evidence only.

## Authorized sequence

1. Record and commit this Work Order as C2. C2 is a non-empty governance-safe candidate identity: it adds the fresh authorization and makes the exact v0.3.0 source tree immutable without amending or reclassifying C.
2. From a clean C2 worktree, run the complete root pytest suite using a fresh repository-external explicit `--basetemp`, then record its exact result and cleanup state.
3. Run the required `pip check`, build the Windows onedir artifact from exactly C2 using the established packaging procedure, create a new ZIP in a new ET-086 staging location, and record its identity and validation.
4. Run the required fresh offline security evidence procedure bound to C2 and the new artifact. Create local/publication-ready checksum evidence only.
5. After all artifact facts exist, create formal v0.3.0 Release Notes, Release Declaration, and a contemporaneous Execution Record. Commit those documents as E2. E2 must identify C2 and the new artifact facts but must not identify its own future SHA.

## C2 and evidence boundaries

- Current `pyproject.toml` already records `0.3.0`; that historical version state does not promote quarantined C.
- C2 must contain no artifact hash, E2 SHA, tag identity, publication identity, or post-publication fact.
- Build source must be exactly C2 and tracked files must have no drift before build.
- The new artifact must not overwrite, reuse, or be confused with `C:\tmp\wuzhi-invest-et083-9eecda3\WAR-Pro-v0.3.0-windows-x64.zip`.
- `wheelhouse/` is the existing, intentionally visible, untracked local dependency artifact. It must not be staged, modified, deleted, or ignored.

## Stop conditions

Stop and record without remediation if any of the following occurs: tracked-source drift; a product assertion, test, collection, packaging, artifact-identity, source-provenance, or substantive security failure; `PermissionError`/`WinError 5`; a required tool/evidence procedure unavailable under its governing constraints; or a mismatch between C2 and the build source/artifact evidence.

No ACL, product, test, fixture, pytest-configuration, version, dependency, or historical-artifact change is authorized by this Work Order.

## Explicit exclusions

This Work Order does not authorize changing ET-083; accepting C or the ET-083 ZIP; RR-005; RB-4/RB-9/RB-10/RB-11 disposition; REQ-12214 promotion; release readiness; tag; push; GitHub Release; upload; publication; published checksum; release authorization; post-publication attestation; or an attempt to resolve the published-checksum ↔ readiness/authorization/publication circularity.

## Completion criteria

The Execution Record must contemporaneously identify C2; exact commands, tools, outputs, and exit codes; fresh regression, build, artifact, validation, scan, and checksum evidence; Release Notes and Declaration boundaries; E2 linkage; all Git-integrity checkpoints; remaining governance predecessors; and an organization-independent review requirement.

## Traceability

ET-082; IR-139; ET-082-R1; IR-140; ET-084; IR-141; ET-085; IR-142; IR-137; RR-004; ADR-0012 D12; RCR-007; RB-4; RB-9; RB-10; RB-11; REQ-12214.
