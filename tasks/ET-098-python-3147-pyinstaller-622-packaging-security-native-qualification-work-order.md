# ET-098 Python 3.14.7 + PyInstaller 6.22.0 Packaging, Security, and Native Qualification

| Field | Value |
|---|---|
| Date | 2026-08-13 |
| Predecessor | IR-154 rejected ET-097's obsolete waiting rationale; ET-097 remains stopped / not qualified |
| Source boundary | Current tracked `main` source at the start checkpoint; runtime/toolchain change creates a diagnostic lineage |
| Runtime target | Official CPython 3.14.7 Windows x64, subject to fresh official provenance verification |
| Packaging target | Official PyInstaller 6.22.0 from PyPI, including its Tcl/Tk 9 embedded-data support |
| Artifact class | Diagnostic / toolchain-requalification artifact only |
| Publication | Prohibited |

## Purpose and authorization

IR-154 establishes that PyInstaller 6.22.0 was officially released on 2026-08-08 and
contains the relevant Tcl/Tk 9 embedded-data hook correction. ET-098 is the append-only
successor that requalifies the Python 3.14.7 and PyInstaller 6.22.0 toolchain. It does not
reopen or revise ET-097, and it does not authorize release preparation or publication.

The work starts by capturing repository identity, tracked/untracked state, upstream relation,
tags, worktrees, diffs, and the predecessor records ET-097/IR-154, ET-096/IR-153,
ET-095/IR-152, ET-094, ET-093/IR-151, and ET-092/IR-149. Historical artifacts and raw
evidence remain physically and semantically preserved: ET-094 is stopped/historical,
ET-096 is diagnostic/unqualified, ET-097 is a stopped cycle, and any ET-098 package is
diagnostic only.

## Execution sequence

1. Record a fresh Git and environment checkpoint: root, branch, HEAD, parent, subject,
   `origin/main`, ahead/behind, local/remote tags, worktree count, raw `git status --short`,
   staged/unstaged tracked diffs, and `git diff --check`.
2. Verify official CPython 3.14.7 and PyInstaller 6.22.0 release provenance. Record URLs,
   package/installer hashes where available, installed executable/module versions, and reject
   dev builds, source snapshots, local patches, monkey patches, or arbitrary wheels.
3. Use an isolated environment only. Restore the existing project dependency closure; record
   exact commands, stdout/stderr, exit codes, Python/pip/pytest/PyInstaller/Tcl-Tk versions,
   `pip check`, import sanity, configuration/schema load, and source GUI-startup sanity.
4. Inspect Tcl/Tk 9 layout and `init.tcl`, then make a fresh PyInstaller 6.22.0 diagnostic
   onedir build. Preserve source identity, command, timestamps, raw output, artifact inventory,
   hashes, Tcl/Tk embedded-data paths, and build exit result. Do not reuse an older artifact.
5. Run a fresh security scan only against that diagnostic artifact. Preserve untouched raw
   Grype JSON bytes, calculate its SHA-256, validate it with an independent JSON parser, and
   place any normalized derivative in a separately named file with its own hash and derivation
   metadata. Record Grype version and DB identity.
6. Review every High/Critical result. CVE-2026-7210 must be absent. CVE-2026-15308 and
   CVE-2026-3087 require affected component/path, fixed-version evidence, Windows relevance,
   source reachability, and a policy-backed disposition. No suppression, allowlist, severity
   downgrade, or risk acceptance is authorized. Any unresolved policy-blocking High/Critical
   finding stops qualification.
7. Execute the packaged startup and controlled clean-exit smoke in native Windows. Capture
   process identity, timestamps, launch/close procedure, logs, startup state, exit result, and
   orphan-process check. A timeout or kill is a failure, not evidence of clean exit.
8. Execute the full regression in qualified native, non-admin Windows Context B. The required
   evidence includes `whoami`, elevated=false, Windows/PowerShell versions, source identity,
   raw status, Python/pytest parity, `PYTEST_ADDOPTS`, TEMP/TMP, exact command, stdout/stderr,
   exit code, explicit session-finish marker, and post-run temp lifecycle. The baseline is
   `572 collected, 565 passed, 7 skipped, 2 warnings, exit 0`. Assertion/collection/setup
   failures, `PermissionError`, `WinError 5`, or another summary are STOP conditions.

## Source, candidate, and Git boundary

No product logic, business rules, tests, dependencies, or release material may be changed.
If an upstream-supported, minimal tracked packaging-spec/configuration correction proves
necessary, first document its cause, candidate identity consequence, and affected regression;
then modify only that configuration. Any product-logic change stops ET-098 and requires a new
work order/candidate decision.

Checkpoint Git integrity after the Work Order, before every tracked change, before build,
after build, after native regression, after scan, and before/after commit. Never use an ACL
or elevation workaround. Do not alter the existing untracked historical evidence.

## Stop conditions and release boundary

Stop and record **Stopped / not qualified** for unverifiable runtime/package provenance,
dependency failure, `pip check` failure, source sanity failure, missing Tcl/Tk data, failed
build/startup/clean exit, absent native Context B evidence, invalid raw Grype JSON,
unresolved blocking High/Critical finding, a permission failure, required product-logic
change, or inability to retain Git/evidence integrity.

ET-098 can be reported as **Completed — Requalified / Organization-Independent Review
Pending** only after every runtime, dependency, packaging, smoke, Context B regression,
security, evidence-integrity, and Git gate passes. Even then, it remains a diagnostic
toolchain-requalification artifact. No final candidate ZIP, Release Notes, Release
Declaration, E3, RR-005, tag, push, GitHub Release, publication, checksum claim, RB
disposition, REQ-12214 promotion, or release authorization is permitted.

## Required completion record

The execution record must report the repository and authorization reconstruction, IR-154
decision, Work Order timing, start/final runtime and PyInstaller versions, official 6.22.0
authenticity, Tcl/Tk and `init.tcl` evidence, source/candidate identity, source files changed,
dependency and source sanity, build command/result/artifact identity, packaged startup and
clean exit, Context B authenticity and regression summary, temp lifecycle, security raw/parse
evidence and CVE dispositions, historical-artifact preservation, prohibited-action compliance,
files/evidence saved, commit details, final decision, independent-review status, and exact next
step.
