# IR-158 Organization-Independent Review of ET-100 Native Human Context B Tcl/Tk Source-Runtime Reproduction

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-100 Work Order and Execution Record; `evidence/et-100`; ET-099 / IR-157; ET-098 / IR-155; IR-156 |
| Review method | Fresh repository, Git, raw-evidence, and record reconstruction; no runtime remediation or execution |
| Decision | **Approved with Observation** |
| ET-100 disposition | **Stopped / reproduced in native Context B / not qualified** |
| Release / publication | Not authorized |

## 1. Organization-independence and repository baseline

No available record shows that this reviewer authored ET-100, ran its Context B commands,
made its stop decision, or supplied its successor. The review is therefore independent of the
captured execution, subject to the normal limitation that a retained transcript cannot
cryptographically prove who operated its terminal.

Fresh reconstruction found repository root
`C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`, and HEAD
`146e5d152da5e9f7b120f97ea813d90e0108d8e6` with parent
`31e65e6a5fed8c8784f56f711aaff0655a6499c3` and subject
`docs(ir-157): independently review et-099 source-runtime stop`. `origin/main` is
`0` commits ahead and local HEAD is `130` commits ahead of it. There is one worktree;
the tags pointing at HEAD are none. `git diff --cached --quiet`, `git diff --quiet`,
`git diff --check`, and `git fsck --no-dangling` pass. The worktree has preserved,
untracked ET-100 records/evidence and earlier historical material; the index is empty and
the tracked tree is clean.

## 2. Human Context B authenticity and binding

The primary raw transcript is
`evidence/et-100/raw-transcript-20260813-133420244.txt`. It records timestamped commands,
stdout, stderr, and exit codes for the elevation check, Git binding, environment capture,
target identity, layout inspection, import gate, and Tcl gate. It records user
`msi\林豐穎`, Windows PowerShell Desktop 5.1, the repository current directory,
`Administrator=False`, branch `main`, HEAD `146e5d152da5e9f7b120f97ea813d90e0108d8e6`,
and clean staged and unstaged tracked diffs.

The evidence is consistent with a native, logged-in, non-Administrator Windows PowerShell
Context B run and is materially stronger than ET-099's Context A record. A transcript alone
does not independently attest to the physical terminal provenance, so this review accepts
the recorded Context B claim as evidence rather than treating it as absolute proof.

## 3. Runtime identity, environment, and layout

The directly invoked target is `.et098\venv\Scripts\python.exe`: CPython `3.14.7`,
64-bit, with `sys.prefix` in `.et098\venv` and `sys.base_prefix` in
`.et096\python3147full`. `_tkinter.pyd` resolves from the latter runtime's `DLLs` folder;
reported Tcl and Tk versions are both `9.0`. `TCL_LIBRARY` and `TK_LIBRARY` are empty in
the shell capture and `None` in the target process. No override-clearing, alternate library
injection, PATH mutation for Tcl/Tk, startup wrapper, copied `init.tcl`, ACL change, or
elevation is evidenced.

The captured layout contains `tcl90.dll` and `tcl9tk90.dll`. The runtime searched
`.et096\python3147full\tcl\tcl9.0`, while the discovered script is at
`.et096\python3147full\tcl\tcl9.0\tcl_library\init.tcl`. This supports a
resource-resolution/layout mismatch. It does not prove installation corruption, identify a
specific defective component, or establish whether the base-runtime/venv linkage is causal.

## 4. Gate evidence and formal disposition

`import _tkinter` and `import tkinter` pass; import success does not establish Tcl script
library initialization. The primary `tkinter.Tcl()` gate exits `1`. PowerShell 5.1 retains
only its native-command wrapper error in that transcript, but the separate valid supplemental
capture `tcl-supplement-20260813-133843273.{txt,stdout.txt,stderr.txt,py}` preserves the
same target, no overrides, `Administrator=False`, exit `1`, and the exact failure:

```text
_tkinter.TclError: Cannot find a usable init.tcl in the following directories:
    {...\python3147full\tcl\tcl9.0}
```

The generic Tcl sentence that follows is diagnostic text, not proof that Tcl was installed
incorrectly. `info patchlevel` and `info library` did not run. `TK_EXECUTED=False` is
recorded, so `tkinter.Tk()` was correctly not forced after the Tcl stop gate.

The earlier `20260813-133657758` supplement is retained append-only but is invalid as Tcl
qualification evidence: its Python command has a `SyntaxError` caused by command-line
quoting. The Execution Record identifies this limitation and does not use it to establish
the Tcl outcome. Raw evidence timestamps, contents, exit codes, and the record's account
are internally consistent. **ET-100 is correctly classified Stopped / reproduced in native
Context B / not qualified**, rather than Completed, Failed, or Aborted.

## 5. Scope boundaries and causality

ET-098/ET-099 Context A evidence recorded the same Tcl-initialization failure. The native
Context B reproduction means a Context-A-only explanation is no longer sufficient. The
strongest supported cause is **installation/layout or venv/base-runtime linkage strongly
indicated**. It is not a conclusive installation-defect finding.

Nothing supports a WAR Pro business-logic, application, or repository-test defect: failure
occurs during minimal CPython/Tcl initialization. ET-100 ran no PyInstaller build, packaged
smoke, pytest, Grype scan, tag, push, publication, or release action; therefore it makes no
PyInstaller or security qualification. All release gates remain pending/closed.

## 6. Observations, decision, and successor

| Rank | Finding | Required disposition |
|---|---|---|
| P1 | Natural Tcl initialization fails before the Tk gate, including in captured non-elevated Context B. | Keep ET-100 stopped and do not qualify source runtime. |
| P1 | The `init.tcl` location differs from the runtime's reported search directory. | Investigate read-only; do not repair under ET-100. |
| P2 | The primary PowerShell transcript does not preserve native stderr directly. | The valid separate stderr capture sufficiently supports the conservative stop; retain both. |
| P2 | `evidence/et-100/README.md` still says no evidence is present. | Treat it as stale descriptive text; do not rewrite historical evidence in this review. |
| P2 | Terminal provenance rests on captured evidence and executor representation. | Preserve this authentication limitation as an observation. |

**Final decision: Approved with Observation.** This approves ET-100's stop decision,
Context B reproduction claim as supported recorded evidence, and successor sequencing. It
does not approve remediation, an installation-defect conclusion, product-defect conclusion,
PyInstaller/security qualification, or release/Git closure.

The exact recommended successor is:

> **CPython 3.14.7 / Tcl-Tk 9 Native Runtime Installation Integrity & Venv/Base-Runtime Linkage Investigation**

It must be a read-only root-cause investigation of official CPython 3.14.7 Windows layout,
the actual extracted layout and provenance, `pyvenv.cfg`, base-prefix relationship, Tcl search
rules, and expected `tcl_library` structure. It must not set `TCL_LIBRARY` or `TK_LIBRARY`,
move/copy `init.tcl`, reinstall Python, repair the venv, modify ACLs, elevate, package, test,
scan, tag, push, publish, or release without separately authorized work.

## 7. Artifact state

This IR-158 review is a new append-only, uncommitted governance artifact. It changes no
product source, tests, Python/Tcl/Tk installation, virtual environment, environment
variables, ACLs, ownership, evidence capture, tag, remote, or release state.
