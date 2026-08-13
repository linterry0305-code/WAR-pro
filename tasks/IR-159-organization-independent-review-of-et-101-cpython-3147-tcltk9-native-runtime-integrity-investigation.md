# IR-159 Organization-Independent Review of ET-101 CPython 3.14.7 / Tcl-Tk 9 Native Runtime Integrity Investigation

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-101 Work Order, Execution Record, `evidence/et-101/read-only-capture.md`; ET-100 / IR-158; ET-099 / IR-157; ET-098 / IR-155; ET-096 material; current local runtime and Git state |
| Review method | Fresh, read-only repository/runtime reconstruction and primary-source comparison |
| ET-101 disposition | **Completed** (read-only investigation completed; no runtime qualification or remediation) |
| Root-cause classification | **A. Sufficiently identified**, with corrected scope: local reconstructed runtime-layout integration mismatch |
| Decision | **Approved with Observation** |
| Remediation, release, Git closure | Not authorized by this review |

## 1. Organization-independence gate

The present reviewer did not create or execute ET-101 during this review, alter its evidence, or continue an ET-101 author/executor transcript. The Work Order, Execution Record, and capture are separate, append-only records, and the Work Order requires read-only inspection. The evidence supports an independent **record review**.

No retained identity or organizational-attestation record can prove that the reviewer and ET-101 author/executor belong to different organizations. Accordingly, this is not evidence of legal or corporate organizational separation; it is an organization-independent review in the governance sense, with that limitation retained as an observation.

## 2. Fresh repository and Git reconstruction

| Check | Fresh result |
|---|---|
| Root / branch | `C:\\Users\\林豐穎\\Desktop\\選股測試\\wuzhi-invest-skill` / `main` |
| HEAD / parent / subject | `0f8f89cdf1dda1787895867a4ec0cc4c90443945` / `146e5d152da5e9f7b120f97ea813d90e0108d8e6` / `docs(ir-158): independently review et-100 native tcltk reproduction` |
| `origin/main...HEAD` | `0 131`: local main is 131 ahead and 0 behind |
| Tags at HEAD / worktrees | none / one |
| Index and tracked diffs | no staged or unstaged tracked diff; `git diff --check` passes |
| Object integrity | `git fsck --no-dangling` exits successfully |

The worktree has pre-existing untracked historical material, including `.et096/`, ET-091 through ET-101 records and evidence directories, and `wheelhouse/`. ET-101 artifacts are untracked and are not Git-bound. This review does not rewrite, stage, commit, or otherwise alter them.

## 3. Runtime and venv provenance

Fresh inspection of `.et098\\venv\\Scripts\\python.exe` reports CPython `3.14.7`, 64-bit AMD64. Its `sys.executable`, `sys.prefix`, and `sys.exec_prefix` are in `.et098\\venv`; `sys.base_prefix` and `sys.base_exec_prefix` are `.et096\\python3147full`. `_tkinter.pyd` loads from `.et096\\python3147full\\DLLs` and reports Tcl/Tk API version `9.0`.

`pyvenv.cfg` names the same base runtime, specifies `include-system-site-packages = false` and `--without-pip`, but its recorded creation target is `.et096\\venv147`, rather than its present `.et098\\venv`. That is a relocation/copy indicator. It is not the cause of the Tcl lookup: released `_tkinter.c` reads `sys.base_prefix`, and the observed base prefix is the expected one. The venv's lack of its own Tcl tree is normal for this mechanism.

The base tree contains component MSI files, signed `python.exe` and `_tkinter.pyd`, Tcl/Tk DLLs, and Tcl/Tk scripts. However, the original downloaded installer, its independently verified hash, and a complete installation/extraction transcript are absent. Provenance is therefore **partially proven**, not proof of an unmodified official full installation.

## 4. Source, layout, and causal chain

The released CPython v3.14.7 Windows source constructs `sys.base_prefix + "\\\\tcl\\\\tcl" TCL_VERSION`, verifies only that directory exists, and—when `TCL_LIBRARY` is absent—sets the interpreter variable `tcl_library` to that value before `Tcl_AppInit`. `Tcl_AppInit` calls `Tcl_Init` before Tk initialization. The same module temporarily uses the same derived location around `Tcl_FindExecutable` during module initialization. [CPython `_tkinter.c` v3.14.7](https://raw.githubusercontent.com/python/cpython/v3.14.7/Modules/_tkinter.c)

Actual local paths are:

| Item | Relative path |
|---|---|
| Derived / selected Tcl library | `tcl\\tcl9.0` |
| `init.tcl` | `tcl\\tcl9.0\\tcl_library\\init.tcl` |
| Tcl package index | `tcl\\tcl9.0\\tcl_library\\pkgIndex.tcl` |
| Tcl encodings | `tcl\\tcl9.0\\tcl_library\\encoding\\*.enc` |
| Tk startup script | `tcl\\tk9.0\\tk_library\\tk.tcl` |

The local `init.tcl` itself describes `tcl_library` as the directory containing that file. Thus, once CPython explicitly sets `tcl_library` to the parent `tcl9.0`, Tcl is directed to a directory without `init.tcl`; it cannot naturally discover the nested script directory. The preserved ET-099 and ET-100 failures name that same parent path. This directly explains both Context A and native Context B failures before WAR Pro code, PyInstaller, or `Tk_Init` can run.

This proves a **local runtime integration/layout mismatch**. It does not prove that CPython 3.14.7 generally, the official installer generally, or Tcl 9 generally is defective. The retained evidence cannot distinguish an extraction/reconstruction error from another local packaging/layout transformation. The official Tcl source convention places `init.tcl` in its script-library directory; it does not support treating the parent directory as equivalent. [Tcl `library/init.tcl`](https://core.tcl-lang.org/tcl/artifact?ci=trunk&filename=library%2Finit.tcl)

## 5. Alternative-cause analysis

| Candidate | Disposition | Basis |
|---|---|---|
| Local reconstructed runtime-layout incompatibility | **Root cause, high confidence** | Exact selected path, exact nested `init.tcl`, released source behaviour, and failures in both contexts form a closed causal chain. |
| Official CPython installer/distribution defect | **Unknown, not proven** | Official-install provenance and an untouched reference installation are unavailable. |
| Incomplete/corrupt base runtime | **Plausible provenance explanation, not required** | Scripts/DLLs exist; the causal problem is their level in the local layout. |
| Venv/base-linkage defect | **Ruled out for this failure** | Prefix values are correct and source intentionally uses `base_prefix`. |
| Tcl/Tk DLL mismatch or missing DLL | **Unlikely** | `_tkinter` imports and Tcl/Tk DLLs are present; failure is at script initialization. |
| Unicode/mojibake | **Ruled out as root cause** | Mojibake is console display damage; the Unicode filesystem path resolves to the exact directory named in the exception. |
| TEMP/TMP or PATH contamination | **Unlikely** | The selected location is constructed from `base_prefix`; no evidence links those variables to the observed script path. |
| Context A restriction | **Ruled out as sole cause** | Same failure is retained from native Context B. |

## 6. Boundaries and preservation

ET-101 correctly did not apply `TCL_LIBRARY`/`TK_LIBRARY` overrides, move files, reinstall/reconstruct a runtime, rebuild the venv, change ACLs, elevate, package, test, scan, tag, push, or release. Such an override would be diagnostic only and cannot be represented as the product remedy. No evidence establishes a WAR Pro product defect. PyInstaller 6.22.0 remains unqualified, and the Grype/security gate remains pending.

`.et096`, `.et098`, ET-099, ET-100, and ET-101 evidence are preserved as immutable historical diagnostics. No remediation authorization is created by this review.

## 7. Findings and decision

1. **P1 — Root cause is sufficiently identified at the local integration level.** CPython's Windows search selection and the actual local `init.tcl` depth are directly incompatible.
2. **P1 — The prior wording must not be generalized.** “CPython 3.14.7 Windows Tcl 9 search-layout mismatch” is accurate only when qualified to the observed local layout; a universal CPython or official-installer defect is unproven.
3. **P2 — Venv relocation is a lifecycle/provenance concern, not this failure's causal mechanism.**
4. **P2 — Runtime provenance is incomplete.** A clean, hash-verified official reconstruction is necessary before any claim about the official installer.

**Final decision: Approved with Observation.** ET-101's read-only investigation is complete and its core causal conclusion is approved when stated as a local reconstructed runtime-layout integration defect. Its statement that the observed layout is necessarily an installed CPython/Tcl 9 packaging layout, or that released CPython is itself defective, is not approved.

## 8. Exact recommended successor

> **ET-102 — Controlled CPython 3.14.7 / Tcl-Tk 9 Runtime-Layout Remediation and Clean Official Runtime Reconstruction Qualification**

Phase A must obtain and hash-verify the official CPython 3.14.7 installer, reconstruct a clean isolated runtime without modifying `.et096`, and document its actual Tcl/Tk layout. Phase B must run the natural, no-override `tkinter.Tcl()` / `info library` and `tkinter.Tk()` create/destroy gates in that clean runtime. Only after Phase B passes may Phase C recreate and qualify a new venv, then diagnose PyInstaller, regression, and security gates. It must preserve all historical diagnostics and use one separately authorized remediation path; it must not silently copy or move `init.tcl` into the existing baseline.

## 9. Artifact state

This is a new append-only, uncommitted governance artifact. It makes no runtime, environment, Git index, release, or external-state change.
