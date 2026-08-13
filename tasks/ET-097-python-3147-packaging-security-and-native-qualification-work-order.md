# ET-097 Python 3.14.7+ Packaging Compatibility, Security Findings, and Native Qualification

| Field | Value |
|---|---|
| Date | 2026-08-13 |
| Predecessor | ET-096 stopped / not qualified; IR-153 Approved with Observation |
| Scope | Bounded runtime, packaging, evidence-integrity, and native qualification work |
| Starting candidate boundary | `7da97b4ef7fc3cdf6c20257d0a61fcfca0e87991` historical source baseline |
| Starting diagnostic runtime | CPython 3.14.7 Windows x64 |
| Publication | Not authorized |
| Release decision | Not authorized |
| Organization-independent review | OI Pending |

## Purpose

Resolve or formally disposition the remaining ET-096 blockers before any release-preparation
activity is considered. The work is limited to a fresh, evidence-preserving qualification
cycle. ET-096 artifacts remain diagnostic and historical; they are not promoted, replaced,
or reused as a release candidate.

## Authorization chain and boundary

- ET-094 remains stopped/historical.
- ET-095 reconciliation and IR-152 are prior governance records.
- ET-096 is stopped/not qualified.
- IR-153 is committed as `f7ea55d` and approves only the accuracy of the stopped decision
  and the bounded ET-097 successor recommendation.
- The existing repository `.venv`, tracked product source, and historical ET-094 artifact
  must remain unchanged unless a separately authorized tracked remediation is required.
- Any tracked product-logic change stops this work and requires a new candidate-identity
  decision. A minimal packaging spec/configuration change may proceed only when the
  root-cause evidence shows that it is an upstream-compatible packaging correction.

## Runtime target rule

Stay within the Python 3.14.x series. As of this work order date, the official Python
release schedule identifies 3.14.7 as the released 3.14 patch and 3.14.14 as a future
scheduled release. Re-derive the latest released 3.14.x patch at execution time from
Python.org and record the official installer URL, SHA-256/Sigstore identity, and version.
Never downgrade to 3.14.2 or another runtime known to retain CVE-2026-7210.

The ET-096 Grype evidence reports CVE-2026-15308 fixed first at 3.15.0 and no fixed
version for CVE-2026-3087. Therefore a later 3.14.x runtime is preferred and must be
tested, but cannot be presumed to clear either finding. If no 3.14.x patch clears a
finding, record that fact and complete the applicability/reachability disposition;
do not suppress, ignore, downgrade, or allowlist it merely to obtain a clean scan.

Official references to re-check during execution:

- Python releases: <https://www.python.org/downloads/>
- Python 3.14 schedule: <https://peps.python.org/pep-0745/>
- PyInstaller documentation: <https://pyinstaller.org/en/latest/>

## Authorized execution sequence

1. Reconstruct repository root, branch, HEAD/parent/subject, `origin/main`, ahead/behind,
   tags, worktree count, raw status, tracked staged/unstaged diffs, and `git diff --check`.
   Save a start checkpoint before any new tracked change.
2. Re-read ET-096, IR-153, ET-095/IR-152, ET-094, ET-093/IR-151, ET-092/IR-149 and the
   formal regression baseline. Record the current Python, pytest, PyInstaller, Tcl/Tk,
   Grype, Syft, and database versions.
3. Derive and verify the latest released safe Python 3.14.x patch. Qualify it in an
   isolated environment only. Run dependency installation/restore, `pip check`, import
   sanity, and source GUI startup sanity; preserve stdout, stderr, exit code, and hashes.
4. Review CVE-2026-7210, CVE-2026-15308, and CVE-2026-3087 against fresh scanner output
   and repository source. For each finding record affected component, exact artifact path,
   fixed-version evidence, product use/reachability, attacker-controlled input path,
   policy basis, and final disposition.
5. Reproduce the PyInstaller/Tcl-Tk issue in a diagnostic build. Record Python/PyInstaller/
   Tcl/Tk versions, build command, bundled Tcl/Tk layout, exact `zipfs`/library discovery
   warnings, traceback or startup result, and whether the behavior is upstream packaging
   behavior or WAR Pro logic. Compare an upstream-supported PyInstaller release or hook/
   spec configuration before considering any source change.
6. If and only if the root cause supports it, make the smallest packaging spec/config change.
   Do not monkey-patch the standard library, hex-patch binaries, hand-edit bundled Tcl
   files, disable security behavior, or use arbitrary filesystem workarounds.
7. Build a diagnostic frozen artifact. Record source identity, runtime/tool versions,
   command, raw outputs, exit code, artifact inventory, and SHA-256. It is not a release
   artifact.
8. Perform packaged clean-exit smoke in native Windows execution: launch, observe the
   expected GUI, request a controlled clean exit, capture exit/result, prove no traceback,
   Tcl/Tk startup error, or orphan process. A timeout/kill is a STOP, not a pass.
9. Run the complete regression as qualified native, non-admin Windows Context B. Capture
   raw status, exact source identity, Python/pytest, `elevation=false`, `PYTEST_ADDOPTS`,
   TEMP/TMP, stdout/stderr, exit code, explicit session-finish marker, and post-run temp
   lifecycle. The formal baseline is 572 collected, 565 passed, 7 skipped, 2 warnings,
   exit 0; the ET-096 `445 / 6 / 121 errors` result is historical Context A evidence.
10. Run a fresh security rescan against the diagnostic artifact. Preserve untouched raw
    scanner output as bytes/text, validate JSON independently, and create normalized
    derivatives only separately. Record scanner version, DB identity, artifact hash, and
    SHA-256/provenance for every evidence file.
11. Take checkpoints before/after any tracked remediation, before/after build, after scan,
    and before commit. Decide whether the resulting identity is historical C3, a new
    diagnostic lineage, or an eligible candidate. Do not call it C4 without all gates.

## Evidence integrity requirements

The ET-096 Grype files are preserved historical raw evidence but fail JSON parsing because
Windows path separators were serialized as invalid escapes. ET-097 must not overwrite them.
Capture new scanner output in a fresh file using a byte-preserving method, calculate SHA-256,
record command/provenance, then parse the captured bytes. If the scanner itself emits invalid
JSON, record the parser failure and retain the exact raw bytes; do not silently repair raw
output. Any corrected/normalized JSON must have a distinct filename and explicit derivation
metadata.

## Stop conditions

Stop and record the result if any of the following occurs: no verifiable released 3.14.x
runtime; dependency or `pip check` failure; import/source startup failure; recurrence of
`PermissionError`/`WinError 5`; missing native Context B evidence; PyInstaller failure;
missing controlled packaged clean exit; unresolved policy-blocking High/Critical finding;
unreplayable new scan evidence; need for ACL/elevation workaround; product-logic change;
or inability to preserve Git/evidence integrity.

## Explicitly prohibited

No security suppression, ignore rule, allowlist, severity downgrade, risk acceptance, ACL
workaround, administrator elevation as a test workaround, release ZIP, Release Notes,
Release Declaration, E3, RR-005, tag, push, GitHub Release, publication, or release
authorization is permitted under ET-097.

## Completion decision

ET-097 may be marked **Qualified** only when safe runtime/dependencies, packaging, diagnostic
build, packaged clean exit, native Context B regression, CVE dispositions, new parse-valid
scan evidence, and Git evidence all pass. Otherwise the result must be **Stopped / not
qualified**, with the exact blocker and recommended next work order recorded. Organization-
independent review remains required after completion; release preparation remains outside
this work order.
