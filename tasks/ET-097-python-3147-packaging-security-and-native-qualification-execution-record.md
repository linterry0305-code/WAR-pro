# ET-097 Execution Record

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Work Order | `tasks/ET-097-python-3147-packaging-security-and-native-qualification-work-order.md` |
| Starting commit | `7da97b4ef7fc3cdf6c20257d0a61fcfca0e87991` |
| Governance commit | `f7ea55d` — IR-153 committed before substantive work |
| Final decision | **Stopped / not qualified** |
| Publication | Not authorized |
| OI status | OI Pending |

## 1. Repository and authorization baseline

- Branch: `main`.
- Starting HEAD: `7da97b4` (`docs(ir-152): independently review et-095 reconciliation`).
- `origin/main`: repository was 125 commits ahead and 0 behind at reconstruction.
- Tags observed: `v0.1.0`, `v0.2.0`; no `v0.3.0`.
- One worktree observed.
- The initial worktree had no tracked diff and passed `git diff --check`; ET-091/092/094/096
  records, evidence, `.et096/`, and `wheelhouse/` were untracked preserved material.
- IR-153 was committed as `f7ea55d` before ET-097 work-order execution.

No release, tag, push, publication, or release authorization was performed.

## 2. Runtime and toolchain

The isolated ET-096 environment was reused read-only for diagnosis:

| Item | Observed result |
|---|---|
| Python | 3.14.7, 64-bit Windows |
| pytest | 9.1.1 |
| PyInstaller | 6.21.0 |
| Import sanity | PASS for project imports, pytest, PyInstaller, and jsonschema |
| `pip check` | STOP: isolated interpreter has no `pip` module; ET-096 had recorded host `--python` pip checking |
| Tcl/Tk | Tcl/Tk 9.0.4 runtime files present, direct initialization fails without library variables |

With `TCL_LIBRARY` set to the official runtime's `tcl9.0\tcl_library` and
`TK_LIBRARY` set to `tk9.0\tk_library`, `tkinter.Tcl()` initialized and reported Tcl
9.0.4. This is diagnostic evidence only; it is not yet an approved frozen-app fix.

## 3. Fresh runtime derivation

Python.org was checked on 2026-08-13. The official 3.14 schedule identifies 3.14.7 as
the released 3.14 patch at this point; 3.14.14 is scheduled for a future date. No later
released 3.14.x runtime was found during this reconstruction. The current 3.14.7 target
therefore remains the latest available in-series runtime observed, but it cannot clear
all remaining findings by assumption.

## 4. Security findings

| Finding | Fresh applicability evidence | Disposition |
|---|---|---|
| CVE-2026-7210 | ET-096 3.14.6/3.14.7 diagnostic scans absent the finding | Remediated at runtime-version level; preserve and reconfirm in a new scan |
| CVE-2026-15308 | Grype matched embedded `python314.dll`; repository product source has no `HTMLParser` use and no uncontrolled HTML path identified | Not cleared: scanner/inventory blocker remains until policy accepts the formally documented non-reachability or a fixed supported runtime is available |
| CVE-2026-3087 | Grype matched embedded `python314.dll`; repository product source has no `shutil.unpack_archive()` use or archive extraction path identified | Not cleared: scanner/inventory blocker remains until policy accepts the formally documented non-reachability or an official fix is available |

No suppression, ignore, downgrade, allowlist, or risk acceptance was used. The source
negative evidence is not enough by itself to declare a release security pass.

## 5. Tcl/Tk and PyInstaller root cause

The source runtime contains Tcl/Tk 9 data in the embedded-data layout:

```text
.et096\python3147full\tcl\tcl9.0\tcl_library\init.tcl
.et096\python3147full\tcl\tk9.0\tk_library\...
```

Without explicit `TCL_LIBRARY`/`TK_LIBRARY`, Python fails with:

```text
_tkinter.TclError: Cannot find a usable init.tcl
```

The existing PyInstaller 6.21.0 hook uses the traditional directory heuristic and the
diagnostic frozen output contains `tcl90.dll`, `tcl9tk90.dll`, and `_tkinter.pyd` but no
`_tcl_data` or `_tk_data` directories. The resulting packaged executable did not establish
the WAR Pro window or a controlled clean exit in ET-096.

PyInstaller's official changelog lists support for Tcl/Tk 9 embedded data archives and a
reworked `_tkinter` hook under **The Next Release**, not under the released 6.21.0 section.
This supports an upstream packaging/toolchain compatibility defect. No WAR Pro product
logic defect was established.

## 6. Product boundary and remediation decision

No tracked product source, test, dependency, spec, or ACL file was changed in this pass.
The official upstream-compatible path is to qualify a released PyInstaller version that
contains the Tcl/Tk 9 embedded-data hook fix, then rebuild and retest. An unreleased change
or a local runtime hook/data reshaping workaround is not promoted to a release fix here.

Prohibited approaches were not used: no standard-library monkey patch, binary hex patch,
hand-edited bundled Tcl files, security disablement, ACL workaround, or elevation.

## 7. Evidence integrity observation

`evidence/et-096/grype-diagnostic.json` and `evidence/et-096/grype-3.14.7-diagnostic.json`
remain untouched historical raw files. Both fail standard JSON parsing with an unrecognized
escape caused by Windows backslashes in serialized path fields. They must not be silently
rewritten. ET-097 has not yet produced a fresh scanner invocation or new raw evidence, so
new scan evidence parse validation remains outstanding.

## 8. Qualification gates

| Gate | Result |
|---|---|
| Safe 3.14.x runtime selected | Partial: 3.14.7 remains latest observed; fresh installer provenance not regenerated |
| Dependency qualification | STOP: no pip module in isolated venv |
| Tcl/Tk source sanity | PASS only with explicit library variables |
| PyInstaller/Tcl-Tk compatibility | STOP: released 6.21.0 does not collect the embedded Tcl/Tk 9 layout |
| Diagnostic build | Historical ET-096 build exit 0; not a fresh ET-097 qualification |
| Packaged clean-exit smoke | STOP / not established |
| Native non-admin Context B regression | Not run; separate human/native execution evidence required |
| Formal regression baseline | Historical baseline remains `572 collected, 565 passed, 7 skipped, 2 warnings, exit 0` |
| CVE-2026-7210 | Historical diagnostic scans absent; fresh ET-097 rescan outstanding |
| Remaining High findings | Not formally cleared; release-impacting blockers remain |
| New parse-valid Grype evidence | Not produced |

## Final decision

**ET-097 is stopped / not qualified.** The work established a reproducible Tcl/Tk 9
embedded-data packaging boundary and confirmed that the remaining High findings cannot be
cleared by simply selecting the current 3.14.7 runtime. The next authorized attempt should
start after a released upstream PyInstaller hook fix is available, then repeat dependency
qualification, native Context B regression, packaged clean exit, and fresh parse-valid
security evidence. Release preparation remains prohibited.
