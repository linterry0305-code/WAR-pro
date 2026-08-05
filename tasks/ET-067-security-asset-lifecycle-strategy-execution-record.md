# ET-067 — Security Asset Lifecycle Strategy (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-067-security-asset-lifecycle-strategy-work-order.md` |
| Baseline | HEAD `9d6dd9cf71b63bd033131ce73e207433bddf6de1` |
| Status | Closed — IR-089 approved *(see IR-089; session-level only)* |

## 1. Repository Baseline (re-verified, not assumed)

`git rev-parse HEAD` → `9d6dd9cf71b63bd033131ce73e207433bddf6de1`. `git status --short` at the start of this ET's own execution: `?? evidence/et-066/`, `?? tasks/ET-066-*-execution-record.md`, `?? tasks/ET-066-*-work-order.md`, `?? tasks/IR-088-*.md`, `?? wheelhouse/` — all pre-existing from the prior, uncommitted ET-066 turn; no other dirt. `git diff --check` clean.

## 2. Document ID Derivation

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-066`. `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-088`. Both are this session's own prior, uncommitted files. Next unused, non-colliding identifiers: **ET-067**, **IR-089**.

## 3. Precedent Re-confirmation

Re-read in full this session (not summarized from memory): `tasks/ET-031-dependency-security-evidence-strategy.md`, `tasks/ET-035-dependency-freshness-governance-strategy.md`, `tasks/ET-037-release-readiness-evidence-consolidation-and-final-governance-review.md`, `tasks/ET-033-approved-offline-security-asset-acquisition.md`, `tasks/ET-034-offline-dependency-security-scan-closure-and-evidence-consolidation.md`, `tasks/ET-066-*` and `tasks/IR-088-*` (this session's own prior output), `spec/governance/requirement-change-process.md` (Document ID `GOV-003`), `adr/ADR-0012-windows-desktop-mvp-architecture.md`, `tasks/RCR-007-windows-desktop-mvp-authorization.md`. Findings match the Work Order §2 exactly; no divergence found.

## 4. The Strategy

*(This section is the Repository's citable Security Asset Lifecycle Strategy, in the same role ET-035's own body text serves for dependency-freshness policy. Future work should cite "ET-067 §4.N.")*

### 4.1 Asset Acquisition

Acquiring a security-scanning tool or advisory database for the **first time**, or acquiring a **different** tool/database identity than one already on record, requires an explicit, named Product Owner authorization (mirroring ET-033), stating: exact tool/dataset version; official publisher and release channel; the specific acquisition method (e.g., official GitHub release, official package index); and a commitment to independently verify the acquired artifact's SHA-256 against a publisher-supplied checksum manifest before first use. An acquisition without all of the above is not an Acquisition under this Strategy — it is, at most, an unverified download, and may not be used for any scan.

### 4.2 Asset Verification

At acquisition, and at every subsequent reuse, the tool's own self-reported identity must be captured and recorded: version string (via the tool's own `version`/`--version` output), and for a database, its schema version and build/publish timestamp as reported by the tool itself (not assumed from the acquisition record alone). This value is compared against the last-recorded Acquisition or Refresh event; any mismatch is a Stop Condition (§4.18) — reported, not silently accepted.

### 4.3 Asset Integrity Verification

Independent SHA-256 (or a stronger, then-current standard) hashing of every acquired executable and dataset file, computed locally at acquisition time and re-computed at every reuse. This is a fact-check, not a report-read: the hash used for comparison must be the one computed independently this session, not merely copied from a prior record and assumed still true of the file on disk.

### 4.4 Asset Storage

Acquired tools and datasets are retained **outside** this Repository and **outside** `wheelhouse/` (continuing the ET-033 boundary), at a path recorded in the governing Acquisition/Refresh event. The Repository itself stores only: version, hash, schema, build-time, and provenance evidence — never the binary or dataset file, and never a credential, token, or machine-specific path beyond what is needed to locate the store for review purposes.

### 4.5 Asset Reuse

An already-acquired asset whose integrity (§4.3) and identity (§4.2) still match the last recorded Acquisition/Refresh event **may be reused for any number of future scans without a new acquisition event.** Reuse is this Strategy's *default expectation*, not an exception — this restates and generalizes ET-033's own instruction that "future offline scans must use the local cache with automatic DB update disabled... and retain raw output."

### 4.6 Reuse Authorization

Two tiers, not one:

- **Tool reuse**: hash-identity match (§4.3) alone is sufficient. No separate authorization step is required.
- **Database reuse**: hash-identity match is necessary but not always sufficient. If the database's own tool-reported build age has crossed the operative Refresh Trigger (§4.7), reuse for a scan whose evidence is intended to support a formal engineering or governance claim requires an **explicit, disclosed Product-Owner judgment call**, recorded by name — not silently assumed, and not silently refused. This is the same disclosed-judgment-call discipline this Repository already uses for Release Blocker discharges (GOV-016 RB-1/RB-5, GOV-019 RB-8) applied one layer earlier, to asset reuse itself. Absent that explicit call, the correct action is to halt and escalate (§4.18), exactly as ET-066 did — except that action is now a named, repeatable rule rather than a one-off improvisation.

### 4.7 Refresh Trigger

No Repository document, prior to this one, ever defined a database freshness/expiration threshold (independently re-confirmed by a full-text search of `adr/`, `spec/`, and every `tasks/*.md` file in the prior turn's analysis — the only hits were this session's own ET-066 files). This Strategy closes that gap by formally **adopting**, as deliberate Repository policy — not as an accidental byproduct of a tool default — the following trigger, composed of three independent conditions, any one of which fires a Refresh Trigger:

1. **Age-based**: the database's own tool-reported build age exceeds the scanning tool's own manufacturer-recommended maximum age (at the time of ET-067, Grype's shipped default is 5 days), **unless and until** the Product Owner explicitly adopts a different Repository-specific value in a future Acquisition/Refresh event. Adopting the manufacturer default as the Repository's own baseline — rather than treating it as merely incidental tool behavior — is the specific decision this ET makes to resolve the Tool-Policy-vs-Repository-Governance ambiguity ET-066 encountered.
2. **Release-preparation-based**: a release-candidate or release-readiness evidence-consolidation ET (in the shape of ET-037/ET-038) is being prepared, and no scan has been run against the closure being released within a reasonable window of that preparation (left to that ET's own disclosed judgment, as ET-037/038 already exercised for the original closure).
3. **Explicit-request-based**: the Product Owner requests a refresh at any time, regardless of age or release timing.

### 4.8 Refresh Authorization

A Refresh (acquiring a newer database build or newer tool version while keeping the same tool family) requires the same category of authorization as a first Acquisition (§4.1): named version/source, official-publisher checksum verification, and a new Acquisition-event-shaped record. Refresh Authorization is distinct from Reuse Authorization (§4.6): reusing does not change the asset's recorded identity; refreshing deliberately does.

### 4.9 Refresh Execution

Follow the ET-033 procedure exactly, applied again: identify the official publisher's current release; verify the downloaded artifact's SHA-256 against the publisher's own checksum manifest; extract; hash the extracted executable/dataset independently; record the new version/schema/build-time/hash in a new, dated Acquisition/Refresh record; explicitly note which prior Acquisition/Refresh record this supersedes, so historic evidence remains traceable to the specific, dated asset identity that produced it (never silently orphaned).

### 4.10 Replacement

Replacing the scanning toolchain itself (e.g., moving from Grype/Syft to a different scanner/SBOM-generator family) is treated as a first Acquisition (§4.1), not a Refresh (§4.8/4.9) — it requires the same Product-Owner authorization, plus a stated selection rationale (mirroring ET-033's "Selected solution" table: component, version, role, reason). Prior evidence produced under the replaced toolchain is not retroactively invalidated, but remains explicitly bounded to its own tool/database/scan-time identity (mirroring ET-034's own disclosed limitation: "It does not establish that no vulnerabilities exist... or that a later database would report the same result").

### 4.11 Retirement

An asset (a specific tool version or database build) is retired precisely when a Refresh or Replacement event supersedes it. Retirement must be recorded as part of that superseding event: which record retires which, and on what date — so that any historic scan evidence remains traceable to a specific, named, dated, now-retired asset identity, rather than becoming ambiguous once a newer asset exists.

### 4.12 Evidence Requirements

Every scan attempt — whether it completes or halts at a Stop Condition — must retain: the full asset identity used (§4.2–4.3); the exact tool invocation and its exit code; the raw, unmodified tool output (or the raw diagnostic output that caused a halt); an explicit statement of whether a scan was actually executed (not merely attempted); and SHA-256 cross-references between every evidence file produced. This restates ET-031's Evidence Retention section and the JSON-evidence convention ET-034/ET-038 established, generalized to cover a halted attempt as well as a completed one (a gap ET-034's own text did not need to address, since ET-034 never halted).

### 4.13 Hash Verification Rules

SHA-256 is the Repository's minimum standard (consistent with every prior acquisition/verification record — ET-033, ET-034, ET-062, ET-066). Hashes must be **computed independently** at the time of use, not read from a prior record and trusted without recomputation. A hash mismatch of the tool executable, the database file, or a scan's own manifest/SBOM input is an **unconditional** Stop Condition — never a judgment call, and categorically distinct from a staleness finding (§4.6), which does permit a disclosed judgment call.

### 4.14 Offline Requirements

Every scan or verification invocation must explicitly disable the tool's own auto-update and telemetry/update-check behavior via its documented configuration mechanism (at ET-067's time of writing, for Grype/Syft: `GRYPE_DB_AUTO_UPDATE=false`, `GRYPE_CHECK_FOR_APP_UPDATE=false`, `SYFT_CHECK_FOR_APP_UPDATE=false`), and no network request of any kind may occur during a scan step. This rule is stated as a requirement ("suppress network/update behavior via whatever mechanism the current tool version documents"), not as a fixed flag name, so it survives a tool upgrade that renames or restructures its own configuration variables.

### 4.15 Tool-version Independence

Every rule in this Strategy is expressed as a criterion (hash-match, named-authorization, offline-invocation, evidence-retention, disclosed-judgment-call) rather than a version-pinned procedure. A Grype or Syft version upgrade is a Refresh or Replacement event (§4.8–4.10) executed **under** this Strategy; it does not require a new Strategy ET or an amendment to this document, unless the upgrade changes what "identity" or "validity" fundamentally means (§4.16).

### 4.16 DB-version Independence

The same principle applies to the vulnerability database's own schema version. A new schema (e.g., a hypothetical schema v7 superseding today's v6) is handled as a Refresh or Replacement event under this same Strategy. Only if a new schema changes the *meaning* of identity, validity, or hash-binding themselves (not merely their version number) would this Strategy itself need amendment — via a new documentation-only ET explicitly amending ET-067, mirroring how this Repository handles ADR amendments (additive, explicit, never silent).

### 4.17 Completion Language

Permitted, and only when every relevant criterion above is actually met and recorded: "asset acquisition completed," "asset refresh completed," "asset reuse authorized," "offline scan completed" (this last phrase governed jointly with ET-031's own pre-existing completion-language rule, not superseded by it). None of these phrases ever means "secure," "vulnerability-free," "release-ready," or that any Release Blocker is discharged — restating ET-031's own established discipline. A halted attempt must be recorded as **"Stopped"**, never softened to "completed with limitations" or any equivalent euphemism.

### 4.18 Stop Conditions

A single authoritative list, superseding the pattern of restating Stop Conditions ad hoc in each new ET's own Work Order:

- Any hash mismatch — tool executable, database file, or scan manifest/SBOM input. Unconditional; no override; no judgment call.
- Database reuse past the operative Refresh Trigger (§4.7) without an explicit, disclosed Reuse Authorization judgment call (§4.6) actually being made and recorded.
- Any network access attempted during a step this Strategy requires to be offline.
- A non-zero or unparseable exit/output from the scanning tool.
- Non-empty vulnerability findings — governed separately from this Strategy (preserved as raw findings, no severity classification, no suppression, no allowlist, matching the precedent already established for such findings).
- Any Authorized File Boundary violation in the ET executing under this Strategy.

Any one of these halts the pipeline at that point; only findings up to and including the triggering check are preserved; no claim of safety, completion, or discharge may follow a halt.

### 4.19 Future Compatibility

Restates §4.15–4.16's independence principle, plus: this Strategy applies uniformly to **any** dependency closure requiring a scan — not only the ones named in ET-033/034 (the original eight-package runtime closure) or ET-062/066 (the seven-package packaging-time closure). A future third closure (e.g., a new v0.4.0 feature's dependencies) is scanned under this same Strategy without requiring a new Strategy ET, exactly as a new package added to an existing closure would be.

### 4.20 Relationship with REQ-12216, RB-6, RB-7, RB-10

This Strategy does not implement, advance, or discharge REQ-12216, and does not discharge RB-6 (offline security review), RB-7 (SBOM), or RB-10 (compound blocker requiring REQ-12214 and REQ-12216). It defines the **process** by which future evidence toward REQ-12216 can be produced without re-encountering the specific ambiguity ET-066 hit. Actually producing that evidence — resuming ET-066 or authoring its successor under this Strategy's Reuse/Refresh rules (§4.5–4.9) — remains separate, future, evidence-bearing work, followed by its own GOV reconciliation, exactly matching the established ET→GOV pattern (ET-063→GOV-016, ET-065→GOV-019). This ET makes **no** Requirements Catalog or Traceability Matrix change, and registers **no** new Requirement ID or Release Blocker — confirmed by `git diff --name-only -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` returning empty (§5).

## 5. Boundary Verification

`git status --short` after all writes in this ET: pre-existing `?? wheelhouse/` and the prior, uncommitted ET-066/IR-088 files, plus this ET's own three new untracked files (`ET-067-*-work-order.md`, `ET-067-*-execution-record.md`, `IR-089-*.md`). `git diff --name-only -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md adr/ desktop_app/ tests/ pyproject.toml` returns empty. No file outside the Authorized File Boundary (Work Order §6) was created, modified, or removed.

## 6. Validation

`.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider` → **557 passed, 7 skipped, 2 warnings** (both warnings are the pre-existing `jsonschema.RefResolver` deprecation notices from `tests/test_knowledge_repository_runtime.py:7`, unrelated to this ET). `.venv\Scripts\python.exe -m pip check` → `No broken requirements found.` `git diff --check` → clean, exit 0. No deviation from the pre-existing baseline; this ET changed no source, test, or dependency file, so none was expected.

## 7. Requirements Claim Boundary

**Not claimed by this ET**: REQ-12216 implemented; RB-6/RB-7/RB-10 discharged; v0.3.0 release-ready; any security scan completed; any SBOM produced; ET-066 resumed or re-authorized (resuming ET-066 under this Strategy is a distinct, future, separately-authorized action). **Claimed**: a Security Asset Lifecycle Strategy, covering all twenty required elements, is now defined and citable at `tasks/ET-067-security-asset-lifecycle-strategy-execution-record.md` §4; the specific gap ET-037 flagged and left open ("future refreshes require the then-applicable authorization and governance process") is now closed at the policy level.

## 8. Acceptance Criteria Results (against Work Order §7)

| # | Criterion | Result |
|---|---|---|
| 1 | Duplicate-strategy Stop Condition checked, not triggered | **Met** (Work Order §3) |
| 2 | Architecture/Requirements/ADR-impact Stop Condition checked, not triggered | **Met** (Work Order §3) |
| 3 | Document IDs correctly derived | **Met** (§2) |
| 4 | All twenty elements defined, precedent-grounded | **Met** (§4) |
| 5 | No Catalog/Matrix change | **Met** (§5) |
| 6 | No new Requirement/Release Blocker | **Met** (§4.20, §5) |
| 7 | No REQ-12216/RB-6/RB-7/RB-10 claim | **Met** (§7) |
| 8 | Regression/`pip check`/`git diff --check` clean | **Met** (§6) |
| 9 | Authorized File Boundary respected | **Met** (§5) |
| 10 | IR-089 produced, disclosed as session-level | See `tasks/IR-089-et-067-security-asset-lifecycle-strategy-review.md` |
| 11 | No commit made by this ET's own execution | **Met** — nothing staged, no commit run |

## 9. Supporting Review

`tasks/IR-089-et-067-security-asset-lifecycle-strategy-review.md` — session-level only, explicitly not organization-independent.

## 10. Staged File List

None. Nothing is staged. No commit is made by this ET's own execution.
