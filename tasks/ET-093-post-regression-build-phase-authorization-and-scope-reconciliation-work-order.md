# ET-093 Post-Regression Build-Phase Authorization and Scope Reconciliation

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Predecessor | ET-092; IR-149 |
| Status | Completed for reconciliation and authorization registration; organization-independent review pending |
| Candidate | C3: `0c289b79b2c4b140a0f3b1321e909e997ba5a99e` |
| Scope | Append-only reconciliation of ET-092's build-phase boundary and authorization of the next local execution phase |
| Publication | Not authorized |

## 1. Purpose and decision boundary

ET-092 was explicitly authorized only through the native Context B regression handoff. IR-149 approved that regression gate with observation and identified C3 as eligible for a separately authorized build source. ET-093 records the resulting scope reconciliation and authorizes the successor local build/evidence phase. It does not retroactively expand ET-092, alter its historical record, or authorize publication or release.

## 2. Fresh reconstruction gate

Fresh checks at ET-093 authoring recorded:

| Check | Result |
|---|---|
| Repository | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD / C3 | `0c289b79b2c4b140a0f3b1321e909e997ba5a99e` |
| Parent | `5bc5ea3b68efa29233483c3bae68a15d0aa29dbb` |
| Subject | `docs(ir-148): review et-091 native validation context` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | `119 / 0` (`HEAD...origin/main`) |
| Tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` tag |
| Worktrees | One |
| Tracked/staged diff | None |
| `git diff --check` | Clean |
| Version | `0.3.0` in `pyproject.toml` |

Untracked inputs are the declared ET-091/ET-092 evidence and records plus `wheelhouse/`. They are not tracked drift. This Work Order and its companion records are new authorized documentation outputs.

## 3. Predecessor findings

- ET-092 Work Order authorized only fresh native regression evidence.
- ET-092 Execution Record states that build, artifact, packaging validation, security scan, checksum, Release Notes/Declaration, E3, RR-005, blocker/requirement disposition, tag, push, publication, and release authorization were pending.
- IR-149 decision: **Approved with Observation** for the C3 native regression gate only.
- C3 is immutable and remains the exact eligible build source. No C4 is required because no tracked source or test defect, regression failure, or C3 identity defect was found.
- IR-148 already qualified native Context B; ET-093 does not create a second context qualification requirement. Build-context evidence must still be captured freshly for the build invocation.

## 4. Authorization-gap finding

The gap is an authorization and sequencing omission, not a product or test defect. ET-092's wording and execution record correctly stopped at regression, but no successor Work Order existed for the remaining local preparation phases. Artifact generation, packaging validation, dependency validation, offline security evidence, local checksum evidence, formal release documents, and E3 therefore remain unauthorized until this successor boundary is accepted and independently reviewed.

ET-092 must not be amended, rewritten, or retroactively treated as authorizing those activities. ET-093 is append-only and preserves the historical boundary.

## 5. Authorized successor

The next execution is separately bounded as:

> **ET-094 — v0.3.0 Build, Artifact Evidence, Security Validation, and Release Documentation Execution from C3**

ET-094 may begin only after ET-093 has completed its required organization-independent review. ET-094 is authorized for local, non-publication evidence production across the phases below, subject to its own execution record and stop conditions.

### Phase A — Build from C3

- Re-derive repository, branch, HEAD, tree cleanliness, and C3 identity immediately before and after build.
- Build only from exact C3 with the existing `desktop_app.spec` and the governed PyInstaller `--onedir` command:
  `.venv\Scripts\python.exe -m PyInstaller desktop_app.spec --noconfirm --clean --distpath "<staging>\dist" --workpath "<staging>\build"`.
- Capture OS, user/elevation, Python, PyInstaller, environment, command, stdout/stderr, and build result.
- Do not edit source, tests, spec, dependencies, ACLs, or ownership.

### Phase B — Fresh artifact

- Produce exactly one fresh `WAR-Pro-v0.3.0-windows-x64.zip` from the C3 build.
- Record exact size, SHA-256, EXE identity, staging path, source binding, and freeze point.
- Keep binaries outside the repository; do not reuse ET-069/ET-073 or other historical bytes as final evidence.

### Phase C — Packaging validation

- Verify ZIP integrity, required resources, `WAR Pro.exe` identity, and the applicable packaged-app checks.
- Record results without modifying frozen artifact bytes.

### Phase D — Dependency validation

- Run `pip check` in the governed environment.
- Record relevant dependency/package integrity and any limitation.

### Phase E — Offline security evidence

- Record scanner version, database identity, scan command, fresh scan result, and exit code.
- No network publication or external release action is included.

### Phase F — Local checksum evidence

- Generate a checksum manifest for the fresh artifact.
- Classify it as local / publication-ready preparation only; it is not published and does not by itself satisfy REQ-12214.

### Phase G — Formal Release Notes

The document must bind C3, artifact name/size/hash, packaging validation, dependency/security evidence, and disclose unsigned status, possible Windows SmartScreen warning, and no automatic update claim.

### Phase H — Release Declaration

The declaration may state only facts known before the evidence commit. It must not self-reference its own final commit SHA and must not claim future publication, release authorization, or a published checksum.

### Phase I — Evidence/documentation commit E3

- Commit C3-bound artifact and evidence documentation only after all preceding local evidence is complete.
- E3 must not claim its own SHA, a tag, push, GitHub Release, publication, blocker discharge, REQ promotion, RR-005 approval, or release authorization.

## 6. Prohibited actions

ET-093 and the authorized ET-094 successor do not authorize: modifying ET-092; changing C3; creating C4; product/test/dependency/ACL changes; tagging; pushing; GitHub Release creation; asset or checksum publication; `Approved for Release`; RR-005; RB-4/RB-9/RB-10/RB-11 discharge; REQ-12214 promotion; or any external release authorization.

## 7. Governance preservation

RB-4, RB-9, RB-10, and RB-11 remain Standing. REQ-12214 remains `implemented (engineering-complete), release-unverified`. The published-checksum readiness/authorization/publication circularity remains unresolved and requires a later, separately authorized governance decision. IR-143 remains a non-blocking append-only reconciliation item; ET-093 does not fabricate a missing historical IR-143 artifact.

## 8. Acceptance criteria

1. Fresh reconstruction and predecessor reads are recorded.
2. C3 remains unchanged and eligible.
3. ET-092 is preserved without retroactive scope expansion.
4. ET-094's local phases and prohibited future actions are explicit.
5. C3 → fresh artifact → fresh evidence → E3 provenance is non-self-referential.
6. No build, artifact, scan, checksum, release document, publication, or release authorization is performed by ET-093.
7. Organization-independent review remains pending before ET-094 execution.

## Traceability

ET-092; IR-149; IR-148; ET-091; ET-090; IR-147; ET-089; IR-146; ET-088; IR-145; ET-086; ET-084; IR-141; ET-082-R1; IR-140; IR-137; RR-004; ADR-0012 D12; RCR-007; Requirements Catalog; Traceability Matrix; Release Readiness Checklist; RB-4; RB-9; RB-10; RB-11; REQ-12214; IR-143.
