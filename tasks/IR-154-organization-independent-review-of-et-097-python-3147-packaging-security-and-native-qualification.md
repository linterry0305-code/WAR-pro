# IR-154 — Organization-Independent Review of ET-097

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-097 Work Order and Execution Record; IR-153; ET-096/ET-095/ET-094 records and preserved evidence |
| Review method | Fresh repository reconstruction, local evidence inspection, and official upstream release-status check |
| Decision | **Rejected** |
| ET-097 qualification | **Stopped / not qualified remains correct; its waiting-state rationale is not correct** |
| Release/publication | Not authorized |

## 1. Organization-independence gate

**Pass.** This review independently reconstructed the Git state and evidence. It is not a
native Context B execution and does not claim to be one. The ET-097 record, its work order,
IR-153, the Tcl/Tk evidence, the two named CVEs, the stop decision, commits `881091d` and
`f7ea55d`, and the upstream PyInstaller status were all examined. The review found a
substantive contradiction in the ET-097 upstream-status claim, described below.

## 2. Fresh repository baseline

| Check | Result |
|---|---|
| Root / branch | `C:\\Users\\林豐穎\\Desktop\\選股測試\\wuzhi-invest-skill`, `main` |
| HEAD | `881091dff2859fc6a3a819f14331cca9c5c1fe35` — `docs(et-097): record packaging qualification stop` |
| Parent | `f7ea55d28dc7447e5009b5f955f3505edaef9962` |
| `origin/main` relation | 127 ahead / 0 behind |
| Tags / worktrees | `v0.1.0`, `v0.2.0`; one worktree |
| Tracked changes | no staged or unstaged tracked diff; `git diff --check` passes |
| Preserved untracked material | `.et096/`, `wheelhouse/`, and `evidence/et-091`, `et-092`, `et-094`, `et-096` |

The untracked evidence was preserved and not changed by this review. It is a provenance
gap: it is not included in the reviewed commits and therefore is not a Git-bound release
evidence trail.

## 3. Commit integrity

| Commit | Parent | Changed files | Assessment |
|---|---|---|---|
| `f7ea55d28dc7447e5009b5f955f3505edaef9962` | `7da97b4ef7fc3cdf6c20257d0a61fcfca0e87991` | adds only `tasks/IR-153-organization-independent-review-of-et-096-python-runtime-security-remediation-and-toolchain-qualification.md` | no product, test, wheelhouse, `.et096`, or historical evidence change |
| `881091dff2859fc6a3a819f14331cca9c5c1fe35` | `f7ea55d28dc7447e5009b5f955f3505edaef9962` | adds only the ET-097 Work Order and Execution Record | no product, test, spec/configuration, wheelhouse, `.et096`, or historical evidence change |

Both commit diffs are whitespace-clean. This review identifies no commit-scope defect.

## 4. ET-097 formal disposition and qualification

**Stopped / not qualified** is supported, rather than Completed, Qualified, or
release-ready. At the review point, there is no ET-097-native Context B regression,
no valid new Grype JSON, no qualifying packaged clean-exit smoke, and the two High
findings have no accepted disposition. No release action occurred.

However, the stated explanation that work must wait for an upstream PyInstaller release
is false on the stated date. That makes the ET-097 record unsuitable as the current
strategy document even though its non-qualification outcome remains sound.

## 5. Tcl/Tk 9 reproduction and root cause

The preserved isolated environment reports CPython `3.14.7` (64-bit), PyInstaller
`6.21.0`, and Tcl/Tk `9.0.4`. The runtime contains:

```text
.et096\\python3147full\\tcl\\tcl9.0\\tcl_library\\init.tcl
.et096\\python3147full\\tcl\\tk9.0\\tk_library\\...
```

With no library variables, Tcl initialization raises `_tkinter.TclError: Cannot find a
usable init.tcl`; setting `TCL_LIBRARY` and `TK_LIBRARY` to those data directories allows
diagnostic source initialization. The preserved PyInstaller 6.21.0 frozen layout contains
`tcl90.dll`, `tcl9tk90.dll`, and `_tkinter.pyd`, but no `_tcl_data` / `_tk_data` data
directories. Its build success is not a successful GUI launch or controlled clean exit.

Classification: **PyInstaller/Tcl/Tk distribution compatibility limitation, high
confidence**. No WAR Pro source, native GUI, application assertion, or business-logic
defect is established. The environment-variable probe is diagnostic evidence only and
must not be adopted as a frozen-app workaround.

## 6. Released upstream status — substantive finding

The official PyInstaller changelog records **PyInstaller 6.22.0, released 2026-08-08**.
It explicitly implements support for Tcl/Tk 9 builds with embedded data archives and
reworks the `_tkinter` hooks so missing Tcl/Tk data is detected at build time.

- ET-097 execution was recorded on 2026-08-13.
- Its statement that the same change was only under “The Next Release” is stale/incorrect
  as of that date.
- The released, upstream-supported successor is PyInstaller 6.22.0; an unreleased build,
  arbitrary commit pin, unofficial wheel, or local hook patch is neither needed nor
  authorized.

This changes the appropriate next action from **waiting** to a fresh qualification run.
It does not prove that the application passes with 6.22.0.

Official source: <https://pyinstaller.org/en/latest/CHANGES.html> (6.22.0, issue #9470).

## 7. Python runtime and security disposition

Python.org records Python `3.14.7` as released on 2026-08-05; PEP 745 lists 3.14.8 as a
future release. The official Windows x64 installer checksum is
`9d9eb2709ef81bf5cd30db3c2096bdbc4ea10087c22e62f27d356b36f6ae9649` and a Sigstore
bundle is provided. No later released 3.14.x runtime was identified at this review point.

Official sources: <https://www.python.org/downloads/release/python-3147/> and
<https://peps.python.org/pep-0745/>.

| Finding | Fresh review disposition |
|---|---|
| CVE-2026-7210 | The historical 3.14.7 diagnostic text does not list it, consistent with runtime-version remediation. It is **not a fresh, parse-valid scan pass**, so must be reconfirmed in the successor. It does not retroactively become an ET-097 blocker. |
| CVE-2026-15308 | Historical 3.14.7 diagnostic text identifies `python314.dll`, severity High, and first fixed version 3.15.0. A repository search found no direct `HTMLParser` use or uncontrolled HTML input path, but that negative evidence is not a policy clearance. **Unresolved release blocker.** |
| CVE-2026-3087 | Historical 3.14.7 diagnostic text identifies `python314.dll`, severity High, Windows-only `shutil.unpack_archive()` drive-path behavior, and no fixed version. No direct archive extraction path was found, but this is not a policy clearance. **Unresolved release blocker.** |

No suppression, allowlist, severity downgrade, waiver, or risk acceptance is evidenced or
authorized. A clean 3.14.x alternative cannot be claimed: 3.14.7 remains affected by the
two unresolved findings, while 3.15.0 is outside ET-097's 3.14.x rule.

## 8. Grype, Context B, and smoke gates

Both ET-096 Grype files remain byte-preserved but fail standard JSON parsing because their
Windows path strings use invalid JSON escapes. Their SHA-256 values at review were:

```text
evidence/et-096/grype-diagnostic.json        189C9AE722889A752A24E92F37A2A7323DC19ADD7E6A96A0AB956B03500A2135
evidence/et-096/grype-3.14.7-diagnostic.json 4F3735BCCAD00896838BDA7571B059A3ADC59D851B3D2BEF23096FF193F4DC15
```

They are readable historical observations, not replayable JSON evidence. ET-097 did not
create a new scan, so it cannot pass evidence-integrity or security-qualification gates.

The formal earlier baseline is `572 collected, 565 passed, 7 skipped, 2 warnings, exit 0`.
The ET-096 `445 passed, 6 skipped, 121 errors, exit 1` result is Context A temporary-path
permission evidence, not a product regression and not Context B qualification. No native,
non-admin Context B run for the changed runtime/toolchain exists. Likewise, a packaged
clean exit has not been demonstrated; the Tcl/Tk startup gate failed first, so clean exit
cannot be credited.

## 9. Candidate, preservation, and release boundary

C3 and the ET-094 artifact remain historical stopped-cycle material. The runtime/toolchain
change creates a new diagnostic lineage and cannot be called C4 or release-ready. No final
release artifact, Release Notes, Declaration, E3, RR-005, tag, push, GitHub Release,
publication, release authorization, RB disposition, or REQ-12214 promotion was created.

The `.et096/`, `wheelhouse/`, ET-094 artifact, and ET-096 evidence remain physically
preserved but are not present in either reviewed commit. They must not be altered,
retrofitted, or promoted as a release artifact.

## 10. Ranked findings

1. **P1 — ET-097 successor strategy is factually obsolete:** released PyInstaller 6.22.0
   was available before the ET-097 record was written; its waiting-state recommendation is
   unsupported.
2. **P1 — Security qualification remains blocked:** CVE-2026-15308 and CVE-2026-3087 are
   unresolved High findings; no waiver or fully evidenced reachability disposition exists.
3. **P1 — Native qualification remains absent:** no current-toolchain Context B regression
   or controlled packaged clean-exit evidence exists.
4. **P2 — Evidence integrity gap:** ET-096 Grype output is invalid JSON and ET-097 produced
   no replacement parse-valid raw scan.
5. **P2 — Commit-provenance gap:** substantial historical evidence remains untracked.

## 11. Final decision and successor

**Rejected.** IR-154 rejects approval of ET-097 as an accurate remediation/waiting-state
record. It does **not** authorize a release, change ET-097 to Completed, or establish a
qualified toolchain. Its stopped/not-qualified result remains in force for independent
gating reasons.

Create a fresh, append-only successor work order: **ET-098 — Released PyInstaller 6.22.0
with Python 3.14.7 packaging, security, and native Context B qualification**. Do not reopen
or edit ET-097 retroactively.

The exact trigger for starting ET-098 is already satisfied: **PyInstaller 6.22.0 was
released on 2026-08-08 with the required Tcl/Tk 9 embedded-data hook support.** Before any
release decision, ET-098 must record installer/Sigstore provenance; build an isolated
3.14.7 + 6.22.0 environment; restore dependencies and run `pip check`; perform source
sanity; build the diagnostic onedir artifact; prove clean GUI launch and controlled exit;
run the full native non-admin Context B regression; rescan with byte-preserved,
independently parseable JSON; and formally disposition every High/Critical finding. A
release boundary stays closed unless every gate passes.

## 12. Review artifact scope

This artifact changes only this review record. It does not modify product source, tests,
dependencies, packaging configuration, historical evidence, remote state, or publication
state.
