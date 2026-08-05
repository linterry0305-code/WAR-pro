# ET-068 — Release Artifact and Checksum Publication Strategy (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md` |
| Baseline | HEAD `25f632e2ec31bd10ff4e2da86ee7ba54b30ce289` |
| Status | Complete — session-level review only (IR-094); organization-independent review pending |

## 1. Repository Baseline (re-verified, not assumed)

`git rev-parse HEAD` → `25f632e2ec31bd10ff4e2da86ee7ba54b30ce289`. `git log -1 --pretty=%s` → `docs(ir-093): independently review GOV-020 reconciliation`. `git log -1 --pretty=%P` → `fdd74869a475c8949d208c34fb09440c3551d2ae`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `git rev-list --left-right --count HEAD...origin/main` → `51 ahead / 0 behind`. `git status --short` → only `?? wheelhouse/`. `git diff --stat` and `git diff --cached --stat` both empty. `git diff --check` clean. `git tag -l` → `v0.1.0`, `v0.2.0`. None of these facts were carried over from any prior session, transcript, or completion summary — all re-derived directly from git objects and the working tree this session.

## 2. Document ID Derivation

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-067`. `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-093`. Next unused, non-colliding identifiers: **ET-068**, **IR-094**.

## 3. Precedent Re-confirmation

Re-read in full this session (not summarized from memory): `adr/ADR-0012-windows-desktop-mvp-architecture.md`, `tasks/RCR-007-windows-desktop-mvp-authorization.md`, `tasks/IR-058-gov-010-independent-governance-closure-review.md` (§23, §24), `tasks/GOV-020-...-work-order.md`, `tasks/GOV-020-...-execution-record.md`, `tasks/IR-093-...md`, `tasks/RC-001-v0.2.0-release-candidate-readiness.md`, `tasks/RA-001-v0.2.0-release-authorization-assessment.md`, `tasks/RP-001-v0.2.0-candidate-bound-release-package.md`, `tasks/FR-001-v0.2.0-final-release-commit-record.md`, `spec/governance/release-readiness-checklist.md`, `spec/04-requirements-catalog.md` (REQ-12214 constraint bullet and Revision History), `spec/governance/traceability-matrix.md` (GOV-008 section), `tasks/ET-031-dependency-security-evidence-strategy.md`, `tasks/ET-035-dependency-freshness-governance-strategy.md`, `tasks/ET-067-security-asset-lifecycle-strategy-work-order.md` and `-execution-record.md`, `tasks/IR-030-...md`, `tasks/IR-089-...md`, `tasks/IR-090-...md`, `desktop_app.spec`, `evidence/et-066/provenance.json`, `evidence/et-066/sha256.json`. Findings match Work Order §2 exactly; no divergence found.

Additional facts independently confirmed this session: `.gitignore` excludes `build/` and `dist/` (PyInstaller's own output directories are already outside version control by existing repository convention, independent of this Strategy). `evidence/et-066/` and `evidence/et-066-r1/` establish a JSON evidence-contract precedent (`contract_version`, `provenance.json` with `head_sha`/`python_version`/`pyinstaller_version`/`desktop_app_spec_sha256` fields, and a companion `sha256.json` recording SHA-256 digests of the evidence set itself) — this Strategy's provenance and evidence-retention rules generalize this exact shape rather than inventing a new one.

## 4. The Strategy

*(This section is the Repository's citable Release Artifact and Checksum Publication Strategy, in the same role ET-035's and ET-067's own body text serve for their governance domains. Future work should cite "ET-068 §4.N" or "ET-068 §4, Decision N.")*

### 4.0 Strategy Decisions (Summary)

| # | Decision | Resolution | Elaborated in |
|---|---|---|---|
| 1 | Canonical Release Artifact | The **ZIP** (`WAR-Pro-v0.3.0-windows-x64.zip`) is the canonical, user-facing downloadable release artifact. `WAR Pro.exe` is the ZIP's internal entry point, not itself separately distributed. | §4.2–4.3 |
| 2 | Checksum Coverage | SHA-256 is published for **both** the ZIP and the EXE inside it — a disclosed judgment call resolving REQ-12214/RB-4's "binary/zip" wording without silently picking one reading. | §4.4–4.5 |
| 3 | Artifact Identity and Freeze Point | The canonical artifact is frozen at **Build Output** — the exact bytes produced by one `pyinstaller desktop_app.spec` invocation plus one immediate zip step. Those bytes never change again through Release Candidate, Authorization, Package, or Final Release. | §4.7–§4.8 |
| 4 | Publication Form | One deterministic plain-text manifest, `WAR-Pro-v0.3.0-SHA256SUMS.txt`, in `sha256sum`-compatible format, mirrored into the Release Notes text and retained as evidence inside the Repository; the manifest itself and the binaries it describes are GitHub Release assets, never committed to the Repository tree. | §4.6, §4.13, §4.15–§4.16 |
| 5 | Work Decomposition | **Multiple ETs**, not one: (a) a Release Candidate Artifact Build ET, (b) a Checksum Generation and Publication Preparation ET — each separately authorized, separately reviewed, and independently revertible. | §4.21 |
| 6 | Release Gate Relationship | REQ-12214 engineering completion, RB-4 discharge, RB-10 discharge, RB-9 discharge, and v0.3.0 publication authorization are **four distinct, sequential, non-implying gates**. None of them may be inferred from another. | §4.18 |

### 4.1 Terminology

- **Release Artifact**: any file produced by the v0.3.0 build/packaging process that is a candidate for distribution or independent verification.
- **Canonical Release Artifact**: the single artifact a user is instructed to download from the v0.3.0 GitHub Release. Fixed by Decision 1 (§4.2) as the ZIP.
- **Freeze Point**: the point in the release process after which a Release Artifact's bytes must never change again, by definition (§4.7).
- **Provenance**: the recorded set of facts binding a Release Artifact to the exact commit, `desktop_app.spec` content, and build-tool versions that produced it (§4.8–§4.11).
- **Checksum Manifest**: the deterministic plain-text file recording the SHA-256 digest(s) of the canonical Release Artifact(s) (§4.6, §4.13).
- **Release Candidate (RC)**: a specific, frozen, evaluated-but-not-yet-authorized candidate for release, following the naming convention `RC-00N` already established by `tasks/RC-001` (v0.2.0). A future v0.3.0 RC will be this Repository's first RC bound to a binary Release Artifact.
- **Publication**: the act of attaching or uploading a Release Artifact and its Checksum Manifest to a GitHub Release, or otherwise making it available for public download. A distinct, later, separately-authorized action — not performed by this Strategy, by either future decomposed ET (§4.21), or by any document this ET produces.

### 4.2 Canonical Artifact Identity (Decision 1)

The v0.3.0 canonical release artifact is **`WAR-Pro-v0.3.0-windows-x64.zip`**, exactly as named in ADR-0012 D4 ("distributed as `WAR-Pro-v0.3.0-windows-x64.zip`"). This is the file a user downloads from the v0.3.0 GitHub Release; it is a folder-in-a-ZIP because PyInstaller `--onedir` mode (REQ-12212, ADR-0012 D4) produces a directory tree, not a single file, and a directory cannot be a single GitHub Release download without first being archived. No installer (`.msi`, `.exe` installer, NSIS, Inno Setup, or similar) is introduced by this Strategy — ADR-0012 registers no such decision, and Mission Decision 1 forbids introducing one without explicit Repository authorization that does not exist.

### 4.3 ZIP/EXE Relationship (Decision 1)

- `WAR-Pro-v0.3.0-windows-x64.zip` — the **canonical downloadable release artifact** (§4.2). This is what appears as a GitHub Release asset and what the Release Notes instruct users to download.
- `WAR Pro.exe` — the **internal entry point** contained inside the ZIP's onedir folder (per `desktop_app.spec`'s `EXE(..., name="WAR Pro")`/`COLLECT(..., name="WAR Pro")` pair), launched by the user only after extracting the ZIP. It is not separately distributed, uploaded, or referenced as a standalone download.
- REQ-12214's text ("release binary/zip") and RB-4's text ("of the release binary") are read together, not in tension: the ZIP *is* the distributed form of the release binary in an onedir build (ADR-0012 D4's own phrase, "onedir folder distribution"); there is no separate, undistributed "binary" reading that excludes the ZIP. RB-4's "binary" and REQ-12214's "binary/zip" both resolve to the same underlying artifact set defined in this section, which Decision 2 (§4.4) covers with dual checksum coverage rather than forcing a single, narrower reading.

### 4.4 Checksum Target (Decision 2)

Per Decision 2, SHA-256 is computed and published for **two** files, both taken from the single frozen build (§4.7), never recomputed from a different build:

1. `WAR-Pro-v0.3.0-windows-x64.zip` (the canonical downloadable artifact, §4.2) — the primary checksum target, satisfying the literal "zip" half of REQ-12214's wording and allowing a user to verify the download without extracting it.
2. `WAR Pro.exe`, extracted unmodified from that same ZIP — satisfying the literal "binary" half of REQ-12214's wording and RB-4's own "release binary" phrase, and allowing a user (or a future offline-scan/SmartScreen-reputation process) to verify the inner executable specifically.

This dual-coverage decision is a **disclosed judgment call**, in the same spirit as GOV-020's RB-6/RB-7 disposition (Decision 2 and Decision 3 there, reasoned symmetrically but reaching different results, disclosed rather than asserted silently): rather than picking one reading of REQ-12214/RB-4's ambiguous "binary/zip" phrasing and leaving the other unaddressed, both artifacts named by that phrasing receive a published SHA-256.

### 4.5 SHA-256 Algorithm

SHA-256 only. No other digest algorithm (SHA-512, SHA-1, MD5, BLAKE2, or any other) is introduced. This is not a preference — it is the only algorithm named anywhere in this Repository's governing text: ADR-0012 D5 ("a SHA-256 checksum of the release zip/executable") and RCR-007 REQ-12214 ("accompanied by a published SHA-256 checksum") are the sole textual basis, and neither names or implies a second algorithm. A future ADR would be required before any additional algorithm could be added; this Strategy does not raise or anticipate one.

### 4.6 Deterministic Checksum Format (Decision 4)

The Checksum Manifest is a single plain-text file, `WAR-Pro-v0.3.0-SHA256SUMS.txt` (naming detailed at §4.13), containing exactly two lines, one per artifact named in §4.4, in the standard `sha256sum`-compatible format:

```
<64-character lowercase hex digest>  <filename>
<64-character lowercase hex digest>  <filename>
```

- Two ASCII spaces between digest and filename (the `sha256sum`/GNU-coreutils convention), enabling verification with `sha256sum -c WAR-Pro-v0.3.0-SHA256SUMS.txt` on any platform with coreutils or Git Bash, without requiring a custom parser.
- Filenames are bare (`WAR-Pro-v0.3.0-windows-x64.zip`, `WAR Pro.exe`), not full paths — the manifest is meant to sit alongside the artifacts it describes, matching `sha256sum`'s own default expectation.
- Encoding: UTF-8, no byte-order mark. Line endings: LF (`\n`) only, including a trailing newline on the final line — chosen for deterministic, platform-independent byte content (a manifest built once and checked into evidence must hash identically regardless of the OS that later re-opens it).
- The manifest itself is deterministic in the sense that, given the same two frozen artifacts, regenerating it produces byte-identical output — no timestamp, hostname, or other non-reproducible field is included in the manifest file itself. (Timestamp, environment, and tool-version *provenance* is recorded separately, per §4.8, not inside the Checksum Manifest.)

### 4.7 Artifact Freeze Point (Decision 3)

The canonical Release Artifact and its companion EXE are frozen at **Build Output** — immediately after one `pyinstaller desktop_app.spec` invocation completes and one immediate zip-packaging step produces `WAR-Pro-v0.3.0-windows-x64.zip`. From that moment forward:

- The ZIP's bytes and the EXE's bytes (both inside the ZIP and, transiently, wherever extracted for hashing) must never be modified, re-zipped, re-signed, re-timestamped, or rebuilt for the purpose of "fixing" or "finalizing" a v0.3.0 release. If any defect is found after this Freeze Point, the correct action is to discard the frozen artifact entirely and restart the build-to-checksum sequence from a fresh PyInstaller invocation — never to patch the frozen bytes in place.
- Every later stage — Release Candidate declaration, Release Authorization Assessment, Release Package, Final Release commit, GitHub Release publication — refers to and ships **exactly** these frozen bytes. None of those later stages may substitute a re-built artifact under the same filename without restarting this entire Strategy's freeze-to-checksum sequence.
- The Checksum Manifest (§4.6) must be computed against this exact frozen artifact, and re-verified (hash recomputed and compared, not merely re-read) immediately before any GitHub Release publication — this is the mechanism that guarantees "the final published artifact and the checksummed artifact are byte-identical," per Mission Decision 3's own requirement.
- Checksum computation must complete, and the Checksum Manifest must exist as retained evidence (§4.15), **before** any v0.3.0 git tag or GitHub Release is created — matching ADR-0012 D12 and RCR-007's shared requirement that the checksum accompany the release, and Section G of the Release Readiness Checklist ("The release candidate identifies its version, target commit, and required artifacts").

Build Output, rather than Release Candidate or Final Release, is chosen as the Freeze Point because it is the earliest point at which the artifact's bytes are actually stable; freezing any later would require re-verifying (not just asserting) that an already-declared "Release Candidate" or "Final Release" artifact still matches its original build bytes — an unnecessary, error-prone extra step this Strategy avoids by making the freeze coincide with the build itself.

### 4.8 Build-to-Checksum Provenance

Every Checksum Manifest must be accompanied by a provenance record, generalizing the existing `evidence/et-066/provenance.json` contract shape (§3), containing at minimum: `head_sha` (the exact commit the build was run against), `head_subject`, `working_tree_status_short` (must show no unexpected dirt beyond the pre-existing `wheelhouse/` untracked entry), `python_version`, `pyinstaller_version`, `desktop_app_spec_sha256` (the hash of the exact spec file content used), the exact build command invoked, the resulting artifact filenames and byte sizes, and a `session_date`. This record must be produced fresh at build time, not reconstructed retroactively from memory or a prior session's summary — matching this Repository's established provenance discipline (`evidence/et-066/provenance.json`'s own closing note: "None carried over from any prior session, transcript, or completion summary").

This Strategy does **not** claim PyInstaller produces bit-for-bit reproducible output across different machines or tool versions; it only requires that the exact versions used are recorded as disclosed provenance, so a discrepancy (if one is ever found) is traceable rather than mysterious.

### 4.9 Commit Binding

The commit named in the provenance record (§4.8) must be a real, committed `HEAD` at build time — never a dirty working tree containing uncommitted product changes. If `git status --short` shows any uncommitted change to `desktop_app/`, `war_pro/`, `evidence/`, `config/`, `desktop_app.spec`, or `pyproject.toml` beyond the pre-existing `wheelhouse/` entry at build time, the build must not proceed until that state is committed or reverted — an artifact built from an uncommitted tree has no citable commit binding and cannot be trusted as this Repository's release evidence.

### 4.10 `desktop_app.spec` Binding

The build must invoke PyInstaller against the Repository's own `desktop_app.spec` file directly (`pyinstaller desktop_app.spec`), never a hand-constructed PyInstaller command line that bypasses it. `desktop_app.spec`'s own content hash (`desktop_app_spec_sha256`, §4.8) must be recorded as part of provenance, because the spec file — not just the Python/PyInstaller version — determines what is packaged (REQUIRED_CONFIG_FILENAMES, exclude lists, onedir-vs-onefile switch). A future spec-file change (even a comment-only edit) changes this hash and must trigger a fresh build-to-checksum cycle under this Strategy, not a silent reuse of a checksum computed against the prior spec content.

### 4.11 Python/PyInstaller Binding

The exact Python interpreter version (from `.venv\Scripts\python.exe -V`) and the exact installed PyInstaller version (`pyinstaller --version` or the installed package's reported version) must be recorded in the provenance record (§4.8), following `evidence/et-066/provenance.json`'s existing `python_version`/`pyinstaller_version` field precedent exactly. A version change from what a prior build used is not by itself a Stop Condition, but it must be disclosed, not silently omitted — consistent with this Repository's general disclosed-judgment-call discipline (GOV-016 RB-1/RB-5, GOV-019 RB-8, GOV-020 RB-6/RB-7, ET-067 §4.6).

### 4.12 Artifact Filename and Version Binding

The canonical artifact filename is fixed by ADR-0012 D4 as `WAR-Pro-v0.3.0-windows-x64.zip`, and the internal executable as `WAR Pro.exe` — both must match the release version exactly (`v0.3.0`, not `v0.3.0.0`, `0.3.0`, or any other variant). This exact filename is reserved for the final, Freeze-Point artifact only (§4.7): any intermediate or rejected build attempt made while iterating toward that final artifact must not be stored, hashed, or referenced under this exact filename — an intermediate attempt is local, disposable build output (already outside version control per `.gitignore`'s `build/`/`dist/` entries) and must use a locally distinguishable name (e.g. a build-attempt suffix) if retained at all, so that a reader can never mistake an intermediate attempt's checksum for the canonical one.

### 4.13 Checksum-File Naming

The Checksum Manifest (§4.6) is named **`WAR-Pro-v0.3.0-SHA256SUMS.txt`** — version-bound, matching the canonical artifact's own `v0.3.0` version string, and using the plural `SHA256SUMS` (not `.sha256` per individual file) because it is a single manifest covering both artifacts named in §4.4, per Decision 4's "reasonable combination" allowance. A future version's manifest follows the same pattern (`WAR-Pro-v{version}-SHA256SUMS.txt`), per §4.20.

### 4.14 Checksum Verification Procedure

A user (or a future reviewer) verifies a downloaded artifact by either:

1. **Automated**: placing the downloaded ZIP (and, if separately obtained, the extracted EXE) alongside `WAR-Pro-v0.3.0-SHA256SUMS.txt`, then running `sha256sum -c WAR-Pro-v0.3.0-SHA256SUMS.txt` (available via Git Bash, WSL, or coreutils on Windows) — a matching result reports `OK` for both lines.
2. **Manual**: computing the digest directly (e.g. PowerShell `Get-FileHash -Algorithm SHA256 <file>`, or `certutil -hashfile <file> SHA256`) and comparing the resulting hex string, case-insensitively, against the corresponding line published in the Release Notes and in the Checksum Manifest.

Both methods must be documented in the eventual v0.3.0 Release Notes/Declaration (a future, separate document this Strategy does not author), per §4.16.

### 4.15 Evidence Retention

The Release Artifact binaries themselves (`WAR-Pro-v0.3.0-windows-x64.zip`, `WAR Pro.exe`) are **never committed to the Repository** — matching this Repository's existing `build/`/`dist/` `.gitignore` exclusion and the general external-asset-storage discipline already established for security-scan tools (ET-067 §4.4: "Acquired tools and datasets are retained outside this Repository"). What **is** retained inside the Repository, once a future build-and-checksum ET actually executes, is text/JSON evidence only, following the `evidence/et-NNN/` directory convention (`evidence/et-066/`, `evidence/et-066-r1/` precedent):

- A provenance JSON (§4.8), extending the `evidence/et-066/provenance.json` contract shape with artifact-specific fields (`artifact_filename`, `artifact_sha256`, `exe_sha256`, `artifact_size_bytes`).
- A copy of the Checksum Manifest text (§4.6, §4.13) itself — plain text, not binary, safe to commit.
- A companion `sha256.json` (mirroring `evidence/et-066/sha256.json`'s own shape) recording the SHA-256 of every evidence file the checksum-generation ET produces, for the evidence set's own integrity.

### 4.16 Publication Preparation

This Strategy, and the future ETs it authorizes the shape of (§4.21), prepare publication evidence only: the frozen artifacts, the Checksum Manifest, the provenance record, and (as a future, separate drafting action) Release Notes text disclosing the checksum values and the verification procedure (§4.14), the unsigned-binary/SmartScreen disclosure already required by REQ-12217, and no auto-update claim (ADR-0012 D12). Actually uploading the ZIP, the Checksum Manifest, or any other file as a GitHub Release asset — i.e., Publication itself (§4.1) — is a separate, later, explicitly-authorized action, out of scope for this Strategy and for both ETs described in §4.21.

### 4.17 No-Push/No-Tag Boundary

No git push, no git tag, and no GitHub Release creation is authorized by this Strategy, by either future decomposed ET (§4.21), or by any evidence-preparation activity described in §4.15–§4.16. Creating a v0.3.0 tag or GitHub Release remains gated entirely behind Section H of the Release Readiness Checklist ("Approved for Release," an identified release commit, a matching version tag, and explicitly granted push/publication authority) — a distinct, later, human-authorized act this Strategy does not perform, anticipate the timing of, or shortcut.

### 4.18 Release-Readiness Boundary (Decision 6)

The following four items are **not equivalent**, and no document produced under this Strategy — nor any future ET it authorizes the shape of — may treat achieving one as automatically achieving another:

1. **REQ-12214 engineering completion**: achieved once a future Checksum Generation ET (§4.21b) is Closed, its evidence (§4.15) independently reviewed, and its SHA-256 values independently re-verified against the frozen artifact (§4.7) — i.e., once a correct, evidenced, published-in-form (though not yet Publication, §4.1) checksum exists for the frozen v0.3.0 artifact.
2. **RB-4 discharge**: a separate, later **governance-layer** act — a future GOV cycle recording RB-4 Discharged, citing the Checksum Generation ET's evidence, following the exact literal-satisfaction discharge pattern GOV-016 applied to RB-1/RB-5, GOV-019 applied to RB-8, and GOV-020 applied to RB-6 (each a *disclosed judgment call recorded in a dedicated GOV Decision*, never automatic from the underlying engineering evidence alone).
3. **RB-10 discharge**: requires **both** REQ-12214 and REQ-12216 fully resolved (IR-058 §23's original RB-10 definition; GOV-018 §8's aggregation-logic precedent). REQ-12216 is currently recorded only as "implemented (engineering-complete), release-unverified" (GOV-020 §5) — its own further resolution is untouched by this Strategy. Completing REQ-12214 alone (item 1, above) narrows RB-10 no further than GOV-020 already narrowed it; it does not discharge RB-10 by itself.
4. **RB-9 discharge** (the ADR-0012 D12 binary-asset Release Gate): requires that Release Gate's own exact checklist wording to first be *authored* — ADR-0012 D12 explicitly left that wording undefined, "left to the v0.3.0 Release Candidate work" — and then *satisfied*. This is strictly larger in scope than RB-4 or RB-10 alone; a discharged RB-4 and RB-10 do not by themselves discharge RB-9.
5. **v0.3.0 publication authorization**: requires Section H of the Release Readiness Checklist in full — an explicit "Approved for Release" record, an identified release commit, a matching version tag, and explicitly granted push/publication authority — which itself requires **all** applicable Release Blockers (RB-1 through RB-12, as they stand at that time) to be resolved or explicitly, disclosedly waived, not merely RB-4/RB-9/RB-10.

This five-item, non-collapsing structure is this Strategy's answer to Mission Decision 6, and is binding on every future ET, GOV cycle, or RC/RA/RP/FR document that cites this Strategy.

### 4.19 Stop Conditions (for future artifact-build and checksum-generation work performed under this Strategy)

- The build was run against an uncommitted or unrecorded commit (§4.9).
- `desktop_app.spec`'s content hash does not match the value recorded at the last successful build-to-checksum cycle, and the discrepancy is not disclosed and re-based on a fresh cycle (§4.10).
- A checksum is computed against an artifact that is not the single frozen Build Output (§4.7) — e.g., a re-zipped, re-built, or hand-edited file.
- Re-verification of the Checksum Manifest immediately before any future publication attempt produces a digest that does not match the originally recorded value (§4.7) — the artifact must be treated as compromised or corrupted, not silently republished.
- Any attempt to introduce an installer, a second digest algorithm, or a code-signing claim without a superseding ADR (§4.2, §4.5, ADR-0012 D5/Alternatives).
- Any attempt, by this ET or a future one citing it, to declare REQ-12214 implemented, or RB-4/RB-9/RB-10 discharged, outside the governance-layer act described in §4.18.
- Any attempt to push, tag, or publish before Section H of the Release Readiness Checklist is satisfied (§4.17).

Any one of these halts the affected work at that point; only findings up to and including the triggering check are preserved; no claim of completion, correctness, or release-readiness may follow a halt.

### 4.20 Future Compatibility and Versioning

This Strategy's rules (artifact identity, freeze point, provenance, naming, evidence retention, publication-preparation boundary, and the five-item Release-Readiness Boundary of §4.18) apply uniformly to any future WAR Pro version that ships a binary Release Artifact, not solely v0.3.0. The filename pattern generalizes as `WAR-Pro-v{version}-windows-x64.zip` / `WAR Pro.exe` (unchanged internal name unless a future ADR changes it) and the manifest pattern as `WAR-Pro-v{version}-SHA256SUMS.txt`. A future version does not require a new Strategy ET to reuse this one, exactly as ET-067 §4.19 established for its own domain — unless a future architecture decision changes the packaging mode (§4.2), the digest algorithm (§4.5), or introduces multiple simultaneous release artifacts of materially different kinds (e.g. an installer alongside the ZIP), any of which would require a superseding ADR and, following it, a superseding or amending Strategy ET.

### 4.21 Work Decomposition for Future Engineering (Decision 5)

Future engineering work toward actually producing and checksumming a v0.3.0 artifact is decomposed into **two separate ETs**, not one combined ET, for the following reasons: (a) **auditability** — each ET's evidence set and review are independently checkable against a narrower, more legible scope; (b) **authorized file boundary** — a build-only ET touches no evidence file the checksum-only ET produces, and vice versa, avoiding an overbroad Authorized File Boundary that would make an unrelated defect in one concern block review of the other; (c) **rollback simplicity** — if the checksum step or its evidence needs to be redone (e.g. a naming defect found at review), the frozen artifact from the build ET does not need to be rebuilt, since it was already independently Closed and reviewed; (d) **Repository precedent** — this mirrors the existing separation between acquisition (ET-033) and consolidation (ET-037/038) for security evidence, and between the packaging-spec ET-062 and any future build-execution ET; (e) **release-gate sequencing** — §4.18 already establishes that engineering completion, governance discharge, Release Gate discharge, and publication authorization are four distinct gates; mirroring that separation one layer earlier, at the engineering-ET level, keeps each gate's supporting evidence traceable to a single, narrowly-scoped authorization:

- **(a) Release Candidate Artifact Build ET**: authorized to run `pyinstaller desktop_app.spec` (§4.10) against a committed `HEAD` (§4.9), producing `WAR-Pro-v0.3.0-windows-x64.zip` and its internal `WAR Pro.exe`, and to record the provenance evidence of §4.8/§4.11 in `evidence/et-0NN/`. Produces no checksum, no manifest, no claim toward REQ-12214.
- **(b) Checksum Generation and Publication Preparation ET**: authorized only after (a) is Closed and reviewed. Computes SHA-256 over the exact frozen artifacts from (a) — never re-runs PyInstaller itself — writes the Checksum Manifest (§4.6, §4.13), retains the evidence of §4.15, and drafts (but does not publish) the Release Notes checksum/verification-procedure text (§4.14, §4.16). This is the ET whose Closure and independent review together satisfy §4.18 item 1 (REQ-12214 engineering completion) — discharge of RB-4 remains a separate, later governance act (§4.18 item 2).

Neither ET tags, pushes, or publishes (§4.17). A future v0.3.0 RC → RA → RP → FR chain (§4.1, `tasks/RC-001`/`RA-001`/`RP-001`/`FR-001` precedent) references both ETs' evidence but is itself later, separate, and still gated by the full Release Readiness Checklist (§4.18 item 5).

## 5. Boundary Verification

`git status --short` after all writes in this ET: pre-existing `?? wheelhouse/`, plus this ET's own two new untracked files at this point (`ET-068-*-work-order.md`, `ET-068-*-execution-record.md`) — `IR-094` is produced next, as a separate step. `git diff --name-only -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md adr/ desktop_app/ desktop_app.spec tests/ war_pro/ config/ schemas/ pyproject.toml` returns empty. No file outside the Authorized File Boundary (Work Order §6) was created, modified, or removed. No build, ZIP, EXE, checksum, tag, or publication action was performed.

## 6. Validation

`.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider` → **557 passed, 7 skipped, 2 warnings** (both warnings are the pre-existing `jsonschema.RefResolver` deprecation notices from `tests/test_knowledge_repository_runtime.py:7`, unrelated to this ET). `.venv\Scripts\python.exe -m pip check` → `No broken requirements found.` `git diff --check` → clean, exit 0. This exactly matches the baseline independently confirmed by GOV-020 §12 and IR-093 §10. No deviation from the pre-existing baseline; this ET changed no source, test, or dependency file, so none was expected.

## 7. Requirements Claim Boundary

**Not claimed by this ET**: REQ-12214 implemented; checksum generated; artifact built; RB-4, RB-9, or RB-10 discharged; v0.3.0 release-ready; v0.3.0 published; any Requirements Catalog or Traceability Matrix change. **Claimed**: a Release Artifact and Checksum Publication Strategy, covering all six named Strategy Decisions and all twenty required elements, is now defined and citable at `tasks/ET-068-release-artifact-and-checksum-publication-strategy-execution-record.md` §4; the gap ADR-0012 D12 explicitly left open ("left to the v0.3.0 Release Candidate work") is now closed at the policy level, and no release-policy question remains for a future engineering agent to decide ad hoc (Work Order §5's own criterion).

## 8. Acceptance Criteria Results (against Work Order §7)

| # | Criterion | Result |
|---|---|---|
| 1 | Duplicate-strategy Stop Condition checked, not triggered | **Met** (Work Order §3) |
| 2 | Architecture/Requirements/ADR-impact Stop Condition checked, not triggered | **Met** (Work Order §3) |
| 3 | Document IDs correctly derived | **Met** (§2) |
| 4 | All twenty elements defined, precedent-grounded | **Met** (§4.1–4.20) |
| 5 | All six Strategy Decisions explicitly resolved | **Met** (§4.0, and each decision's own subsection) |
| 6 | No Catalog/Matrix change | **Met** (§5) |
| 7 | No new Requirement/Release Blocker | **Met** (§4.18, §5) |
| 8 | No REQ-12214/RB-4/RB-9/RB-10 implementation/discharge claim | **Met** (§7) |
| 9 | No build/ZIP/EXE/checksum/tag/publication action performed | **Met** (§5) |
| 10 | Regression/`pip check`/`git diff --check` clean | **Met** (§6) |
| 11 | Authorized File Boundary respected | **Met** (§5) |
| 12 | IR-094 produced, disclosed as session-level | See `tasks/IR-094-et-068-release-artifact-and-checksum-publication-strategy-review.md` |

## 9. Supporting Review

`tasks/IR-094-et-068-release-artifact-and-checksum-publication-strategy-review.md` — session-level only, explicitly not organization-independent.

## 10. Staged File List

Determined at commit time (§ Commit Decision, this ET's Work Order §10): if all Acceptance Criteria are met after IR-094 is produced, exactly three files are staged — `tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md`, `tasks/ET-068-release-artifact-and-checksum-publication-strategy-execution-record.md`, `tasks/IR-094-et-068-release-artifact-and-checksum-publication-strategy-review.md` — and no other path.
