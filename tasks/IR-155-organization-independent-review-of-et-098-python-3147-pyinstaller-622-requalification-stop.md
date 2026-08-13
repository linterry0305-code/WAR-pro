# IR-155 Organization-Independent Review of ET-098

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-098 Work Order and Execution Record; IR-154; ET-097 / IR-154; ET-096 / IR-153; current local runtime state |
| Review method | Fresh local Git reconstruction, non-mutating target-environment reproduction, and official upstream release verification |
| Decision | **Approved with Observation** |
| ET-098 qualification | **Stopped / not qualified** |
| Release / publication | Not authorized |

## 1. Independence gate

**Pass for an evidence review; not a substitute for native Context B execution.** This review was performed from repository evidence and fresh read-only checks. It does not claim to be the Product Owner's native non-admin Context B execution, and no distinct organization identity or authoring/execution transcript is retained that would support such a claim. It can assess the stop decision, but cannot qualify the toolchain, application, or release.

The ET-098 Work Order and Execution Record are both untracked at this review point; their Git provenance is open.

## 2. Fresh repository reconstruction and integrity

| Check | Fresh result |
|---|---|
| Root / branch | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` / `main` |
| HEAD | `f0e3a4e3fdc107fe612efbd5dedb9072e08458dd` |
| Parent / subject | `881091dff2859fc6a3a819f14331cca9c5c1fe35` / `docs(ir-154): independently review et-097 qualification` |
| `origin/main` relation | local `main` is 128 commits ahead, 0 behind |
| Worktrees / current-HEAD tags | 1 / none |
| Tracked changes | no staged or unstaged tracked diff; `git diff --check` is clean |
| Lock / Git processes | `.git/index.lock` absent; no active `git` process observed |
| Object integrity | `git fsck --no-dangling` produced no finding |

The working tree contains untracked `.et096/`, `.et098/`, `wheelhouse/`, historical evidence, and ET-091/092/094/096/098 task records. They are not Git-bound. This is a governance and replayability gap, not evidence of repository corruption. No historical artifact, product source, test, dependency, or packaging configuration was changed by this review.

## 3. ET-098 disposition

**Stopped / not qualified is correct.** The Work Order names source-sanity failure as a STOP condition and prohibits downstream build, packaged smoke, native regression, security scan, and every release action after that gate fails. The execution record follows that boundary.

The earlier temporary-directory failure was a Context A access failure during package restore. The later valid host-pip check establishes that the target environment has no broken declared requirements; it does not erase the independent source-sanity STOP. No diagnostic build, packaged clean exit, Context B regression, fresh parse-valid Grype scan, High/Critical finding disposition, final artifact, tag, push, or publication evidence exists.

## 4. PyInstaller 6.22.0 authenticity and dependency qualification

The official PyInstaller changelog records **6.22.0**, released **2026-08-08**, with Tcl/Tk 9 embedded-data-archive support in `tkinter` hooks and build-time handling of missing Tcl/Tk data. The official PyPI metadata publishes this version for Python 3.14. These sources establish an official release, not a development version.

Fresh local checks observed:

```text
.et098\venv\Scripts\python.exe
Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)]
PyInstaller.__version__ = 6.22.0
importlib.metadata.version('pyinstaller') = 6.22.0
.venv\Scripts\python.exe -m pip --python .et098\venv check
No broken requirements found.
```

The target interpreter has no `pip` module, so `.et098\venv\Scripts\python.exe -m pip check` fails with `No module named pip`; that is an invocation/bootstrap limitation, not a dependency failure. Host-pip's `--python` invocation is a valid check of the target environment.

ET-098 retains no raw installation transcript, downloaded-wheel hash, installer hash, or package manifest that binds this installed copy to the official PyPI file. The local version and metadata are consistent with 6.22.0, but do not independently prove an unmodified official wheel or absence of a local patch.

Official sources: <https://pyinstaller.org/en/stable/CHANGES.html>, <https://pypi.org/pypi/pyinstaller/6.22.0/json>, and <https://www.python.org/downloads/release/python-3147/>.

## 5. Fresh Tcl/Tk source-sanity evidence

The following non-mutating command was run from the repository root with `TCL_LIBRARY` and `TK_LIBRARY` absent:

```powershell
& '.\.et098\venv\Scripts\python.exe' -c "import tkinter; t=tkinter.Tcl(); print(t.eval('info patchlevel'))"
```

The target reports Tcl/Tk `9.0`; `TCL_LIBRARY` and `TK_LIBRARY` are both null. It fails with:

```text
_tkinter.TclError: Cannot find a usable init.tcl in the following directories:
    {C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill\.et096\python3147full\tcl\tcl9.0}
```

`init.tcl` is present at `.et096\python3147full\tcl\tcl9.0\tcl_library\init.tcl`, while the failed interpreter searches its parent `tcl9.0` directory. The recorded process environment uses `C:\tmp` for `TEMP` and `TMP`; no evidence connects that directory to Tcl resource lookup. The failure occurs before source GUI startup and before a PyInstaller build.

## 6. Causality and qualification boundary

| Question | Finding |
|---|---|
| Context A restore / Git errors | Execution-context filesystem permission restrictions; not product regressions. |
| Source `init.tcl` failure | Python 3.14.7 / Tcl-Tk runtime-layout issue in the target source environment. |
| PyInstaller 6.22.0 defect | Not established. The failure precedes PyInstaller execution. |
| Repository configuration defect | Not established. |

A source-sanity failure is not the same as a packaged-executable failure. Conversely, it cannot demonstrate that 6.22.0's packaged-data correction succeeds. No frozen-app result exists.

## 7. Git write restriction and artifact state

The record's `git add` permission-denied result is compatible with a Context A write restriction. Fresh checks found no stale lock, no running Git process, clean tracked diffs, and a clean object database. They do not support a repository-corruption finding.

No ACL/elevation workaround or `git add` test was attempted in this review; a successful add would mutate the index. A native Git-write-capable context may stage only the ET-098 Work Order, Execution Record, and this review after content review. Until then, they are untracked governance records and no commit closure can be claimed.

## 8. Preservation and release boundary

`.et096/`, `.et098/`, `wheelhouse/`, previous evidence, product code, and tests were preserved. No build, packaged smoke, pytest regression, Grype scan, final artifact, Release Notes, Declaration, E3, RR-005, tag, push, publication, or release authorization was performed.

## 9. Recommended successor scope

Create a narrowly scoped successor; do not amend ET-098 to bypass its STOP:

1. Reproduce source-sanity in native non-admin Context B with exact layout, command, environment, and raw output.
2. Establish a supported CPython/Tcl-Tk layout or formally authorized remedy, without treating local `TCL_LIBRARY` / `TK_LIBRARY` overrides as the product fix.
3. Capture official package/runtime provenance, including hashes and raw installation evidence.
4. Only after source sanity passes, build with PyInstaller 6.22.0, run packaged clean-exit smoke, native Context B regression, and a parse-valid Grype scan.
5. Reconcile Git write capability separately and commit only reviewed governance artifacts.

## 10. Ranked findings and final decision

1. **P1 — Source Tcl/Tk sanity is unqualified.** Fresh reproduction confirms the stop gate.
2. **P1 — Toolchain and release remain unqualified.** No fresh build, smoke, Context B regression, or security evidence exists; historical High findings remain unresolved.
3. **P2 — Installed-package provenance is incomplete.** Version and dependency consistency pass, but raw installation and artifact hashes are absent.
4. **P2 — Governance artifacts are uncommitted.** The evidence is reviewable but not Git-bound; no ACL workaround is authorized.

**Approved with Observation.** This approves only ET-098's **Stopped / not qualified** disposition and its release boundary. It does not approve the Python/PyInstaller toolchain, source Tcl/Tk layout, packaged executable, security posture, or release. The next authorized action is the native Context B source-sanity qualification described above.

## 11. Review artifact state

This IR-155 record is newly created and untracked. It intentionally has no commit, tag, push, or publication claim because this context must not bypass the recorded Git write restriction.

