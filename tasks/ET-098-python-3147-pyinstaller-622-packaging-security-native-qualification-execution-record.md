# ET-098 Execution Record

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Work Order | `tasks/ET-098-python-3147-pyinstaller-622-packaging-security-native-qualification-work-order.md` |
| Starting / final decision | **Stopped / not qualified** |
| Stop gate | Isolated dependency restore for official PyInstaller 6.22.0 |
| Publication / release decision | Not authorized |
| Organization-independent review | Pending; do not request until a complete fresh qualification package exists |

## 1. Repository baseline and authorization chain

| Check | Result |
|---|---|
| Repository / branch | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` / `main` |
| HEAD | `f0e3a4e3fdc107fe612efbd5dedb9072e08458dd` |
| Parent | `881091dff2859fc6a3a819f14331cca9c5c1fe35` |
| Subject | `docs(ir-154): independently review et-097 qualification` |
| `origin/main` relation | 128 ahead / 0 behind |
| Tags / worktrees | `v0.1.0`, `v0.2.0`; one worktree |
| Starting tracked diff / `git diff --check` | No staged or unstaged tracked diff; clean |
| Pre-existing untracked material | `.et096/`, `wheelhouse/`, ET-091/092/094/096 evidence and predecessor records; preserved untouched |

Authorization chain: ET-092 / IR-149, ET-093 / IR-151, ET-094, ET-095 / IR-152,
ET-096 / IR-153, ET-097, then IR-154. IR-154 is **Rejected** because its predecessor's
waiting-state explanation became stale, but it preserves ET-097's stopped/not-qualified
result and authorizes ET-098 as the append-only successor. ET-098 Work Order was added
before any installation, build, scan, or regression action.

## 2. Official toolchain status and starting state

PyInstaller's official changelog declares version **6.22.0** released on 2026-08-08. It
adds Tcl/Tk 9 embedded-data-archive support to `tkinter` hooks and moves missing Tcl/Tk-data
detection to build time. This is the authorized upstream remediation path; no source snapshot,
unofficial wheel, local patch, or monkey patch was used.

The isolated ET-098 environment was copied from the preserved ET-096 3.14.7 diagnostic
environment so that historical `.et096` content would not be modified. Before the attempted
install it reported:

| Item | Result |
|---|---|
| Python | 3.14.7 |
| pytest | 9.1.1 |
| PyInstaller | 6.21.0 (starting state; upgrade did not complete) |
| Tcl/Tk direct initialization | Existing ET-096 runtime still requires its embedded-data library layout; not requalified here |
| Candidate/source identity | Unchanged current tracked `main`; no ET-098 candidate is created |

The repository's normal `.venv` remains Python 3.14.2 / PyInstaller 6.21.0 and was used only
as the existing host `pip` launcher. It was not altered. The target environment is
`.et098\venv\Scripts\python.exe` (Python 3.14.7).

## 3. Dependency restore STOP

Exact attempted command:

```powershell
& '.\.venv\Scripts\python.exe' -m pip --python '.\.et098\venv' install --only-binary=:all: --upgrade 'pyinstaller==6.22.0'
```

Raw result (exit code `1`):

```text
Collecting pyinstaller==6.22.0
ERROR: Could not install packages due to an OSError: [Errno 13] Permission denied:
'C:\tmp\pip-unpack-ayuhpr7q\pyinstaller-6.22.0-py3-none-win_amd64.whl.metadata'
Check the permissions.

WARNING: Failed to remove contents in a temporary directory 'C:\tmp\pip-build-tracker-6uevt_0e'.
WARNING: Failed to remove contents in a temporary directory 'C:\tmp\pip-unpack-ayuhpr7q'.
WARNING: Failed to remove contents in a temporary directory 'C:\tmp\pip-ephem-wheel-cache-je2c45gl'.
WARNING: Failed to remove contents in a temporary directory 'C:\tmp\pip-install-_7rwfcen'.
```

The session identity was `MSI\林豐穎` on Windows `10.0.26200.0`, PowerShell `5.1.26100.8875`.
`TEMP` and `TMP` were both `C:\tmp`; `PYTEST_ADDOPTS` was unset. This evidence identifies a
temporary-directory access failure before any PyInstaller package was installed. It does not
establish a product, test, Tcl/Tk, or PyInstaller 6.22.0 defect.

Per the Work Order, dependency restore failure is a STOP condition. No alternate temporary
directory, ACL change, elevation, retry workaround, or environmental mutation was used.

## 4. Gates not run

The following gates are intentionally **not run / not qualified**: package integrity and
actual 6.22.0 executable verification, `pip check`, imports/source GUI sanity, Tcl/Tk 9
layout verification under 6.22.0, diagnostic build, artifact inventory/hash, packaged
startup, packaged clean exit, Context B regression, Grype scan/JSON parsing, CVE-2026-7210,
CVE-2026-15308, CVE-2026-3087, and other High/Critical dispositions.

No claim is made that 6.22.0 resolves this application's packaging behavior. No fresh scan
exists, so no CVE finding is resolved or suppressed. The prior ET-096 invalid-JSON Grype raw
files remain historical observations only and were not read, altered, normalized, or reused.

## 5. Source, artifacts, and prohibited-action boundary

No product logic, test, dependency pin, package spec/configuration, ACL, historical artifact,
or release material was modified. The only tracked-scope documentation added is this record
and the preceding ET-098 Work Order. `.et098\venv` is an untracked isolated copy created for
the failed qualification attempt; it contains no successfully installed 6.22.0 package and is
not a diagnostic build artifact.

No final candidate ZIP, publication artifact, release asset, Release Notes, Release
Declaration, E3, RR-005, tag, push, GitHub Release, publication, checksum claim, RB
disposition, REQ-12214 promotion, or release authorization was performed. ET-094 remains
stopped/historical, ET-096 remains diagnostic/unqualified, ET-097 remains a stopped cycle,
and ET-098 is stopped before build.

## 6. Commit closeout

After this Work Order and execution record were written, the session attempted to stage only
these two ET-098 Markdown files and run `git diff --cached --check`. Git could not create
`.git/index.lock` and returned `Permission denied`; no index change and no commit occurred.
This is recorded as an environment limitation, not bypassed. The exact failed commit message
was `docs(et-098): record toolchain qualification stop`. A native Context B owner may stage
and commit only these two files after reviewing the record; historical untracked evidence and
the `.et098` isolated environment must remain excluded.

## 7. Product Owner Context B dependency/toolchain handoff and fresh verification

The Product Owner reported that native, non-admin Context B successfully installed official
`pyinstaller==6.22.0` into `.et098\venv`, and that the target interpreter reported version
`6.22.0`. This was independently rechecked without changing the environment:

| Check | Fresh observed result | Qualification interpretation |
|---|---|---|
| Target interpreter | `.et098\venv\Scripts\python.exe`, CPython `3.14.7` | PASS |
| Installed PyInstaller | `PyInstaller.__version__` = `6.22.0`; installed distribution `pyinstaller` version `6.22.0`, 1,137 files under target `site-packages` | PASS — released package is present in the isolated target environment |
| Target `pip` invocation | `.et098\venv\Scripts\python.exe -m pip check` exits `1` with `No module named pip` | Tool-bootstrap limitation only; **not** a dependency-consistency result and **not** a dependency failure |
| Authorized host-pip target check | `.venv\Scripts\python.exe -m pip --python '.et098\venv' check` exits `0`: `No broken requirements found.` | PASS — actual dependency qualification |
| pytest import | target reports pytest `9.1.1` | Informational parity evidence |

The original direct target-venv `pip check` command remains an invocation issue because the
isolated interpreter intentionally has no `pip` module. The successful host-pip invocation
targets the same `.et098\venv` interpreter and is the valid dependency-qualification evidence.
No package, dependency pin, or source file was changed during this verification.

## 8. Tcl/Tk source-sanity stop

Fresh target-environment inspection confirms the expected `init.tcl` exists at:

```text
.et096\python3147full\tcl\tcl9.0\tcl_library\init.tcl
```

However, direct target initialization without library-variable overrides fails before source
GUI startup with:

```text
_tkinter.TclError: Cannot find a usable init.tcl
```

The target environment's `Tcl()` initialization searches the parent `tcl9.0` directory rather
than the embedded `tcl_library` directory. This repeats the known Tcl/Tk 9 embedded-data
runtime boundary. Setting `TCL_LIBRARY` / `TK_LIBRARY` is diagnostic-only evidence from ET-097
and is not an authorized frozen-app or source-startup workaround under ET-098.

Per the ET-098 Work Order, source-sanity failure is a stop condition. Therefore the newly
validated dependency/toolchain handoff does not authorize the diagnostic build, packaged smoke,
full regression, or security scan. No claim is made that PyInstaller 6.22.0 fails to solve the
frozen-layout issue; that requires a future authorized build after this source-runtime boundary
is resolved or explicitly qualified.

## 9. Final decision and exact next step

**Stopped / not qualified — Human Execution Required.** The initial `C:\tmp` permission
blocker is resolved for the dependency/toolchain handoff: official PyInstaller 6.22.0 is
installed and the valid dependency check passes. The authoritative current blocker is the
freshly reproduced source Tcl/Tk 9 initialization failure without prohibited library-variable
overrides. All build, smoke, Context B regression, and security gates remain open and must not
be run under this Work Order unless the source-sanity stop is formally resolved.

No Product Owner build, packaged smoke, pytest, or scan command is issued at this point. Doing
so would bypass the Work Order's source-sanity stop condition. A new or amended authorized work
order must first specify a supported way to qualify the official CPython Tcl/Tk 9 runtime
layout without a local environment-variable workaround. It must then provide the exact native,
non-admin Context B command package before those downstream gates are attempted.
