# IR-157 Organization-Independent Review of ET-099 CPython 3.14.7 / Tcl-Tk 9 Source-Runtime Stop

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-099 Work Order, Execution Record, `evidence/et-099`, ET-098 / IR-155 / IR-156, ET-097 / IR-154, and ET-096 records |
| Review method | Fresh repository reconstruction, read-only target-runtime identity and layout inspection, and historical-evidence comparison |
| Decision | **Approved with Observation** |
| ET-099 disposition | **Stopped / not qualified** |
| Release / publication | Not authorized |

## 1. Organization-independence gate

The reviewer did not author the ET-099 Work Order or Execution Record; execute its source-sanity
commands; inspect its installation layout; classify its Context A/B boundary; make its stop decision;
recommend its successor; or retain an authoring/execution transcript continuity that would prevent
independent judgment. **All ten independence questions are No; review proceeds.**

This is an evidence review from the Codex/Work environment. It does not, and cannot, turn this
review into native human-executed Context B evidence.

## 2. Fresh repository reconstruction and Git integrity

| Check | Fresh result |
|---|---|
| Root / branch | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` / `main` |
| HEAD / parent / subject | `31e65e6a5fed8c8784f56f711aaff0655a6499c3` / `f0e3a4e3fdc107fe612efbd5dedb9072e08458dd` / `docs(et-098): close requalification stop governance` |
| `origin/main...HEAD` | `0 129` (local is 129 ahead and 0 behind) |
| Local / remote tags | local `v0.1.0`, `v0.2.0`; the same two tags are advertised by `origin` |
| Worktrees | one |
| Tracked changes | no staged or unstaged tracked diff; `git diff --check` clean |
| Git integrity | `.git/index.lock` absent; `git fsck --no-dangling` exit 0 |

The worktree contains preserved untracked historical material, including `.et096/`,
`evidence/et-099/`, both ET-099 records, earlier ET records, and `wheelhouse/`. This review
does not treat any of that untracked material as committed provenance.

## 3. ET-099 artifact state and formal disposition

The ET-099 Work Order and Execution Record, plus all three `evidence/et-099` files, are
untracked. No ET-099 commit exists. The Work Order requires a genuine non-elevated,
human-executed Context B transcript and stops for missing natural Tcl/Tk resolution,
non-zero gate, or unverifiable Context B authenticity.

The documented result is therefore correctly **Stopped / not qualified**, not Completed,
Failed, or Qualified: imports passed, but `tkinter.Tcl()` failed with exit code 1, no `Tk()`
root gate ran, and authentic Context B evidence was not established. No remediation occurred.

## 4. Execution-context authenticity and historical comparison

ET-099's own environment capture identifies PowerShell 5.1, user `MSI\\林豐穎`,
`elevated=False`, and a Codex/Work terminal. Its raw summary expressly records
`context_b_authenticity=NOT_ESTABLISHED_codex_work_terminal`. Command syntax that resembles
PowerShell is not proof of a separately human-executed terminal. ET-099 therefore provides
**no native Context B qualification evidence**.

The historical record supports a meaningful boundary rather than a product failure: ET-096 and
later Context A records document pytest temporary-directory permission failures and Git-write
restrictions, while `evidence/et-091` contains two native pytest invocations with exit 0 and
`evidence/et-092` contains another exit-0 native regression record. Those earlier results are
for the repository's ordinary `.venv`, not for the ET-099 Python 3.14.7/Tcl-Tk target; they do
not qualify this source runtime. They do support requiring a clean human Context B reproduction
before generalizing a Codex/Work-terminal failure to the installation.

## 5. Runtime, environment, and layout evidence

Fresh read-only inspection of `.et098\\venv\\Scripts\\python.exe` reports Python
`3.14.7`, 64-bit AMD64, with executable and `sys.prefix` in `.et098\\venv` and
`sys.base_prefix` in `.et096\\python3147full`. `_tkinter.pyd` resolves from the base
runtime's `DLLs`; `_tkinter.TCL_VERSION` and `_tkinter.TK_VERSION` are both `9.0`.

`TCL_LIBRARY` and `TK_LIBRARY` were absent in both ET-099's capture and the fresh review
environment. ET-099 directly invoked the target executable, rather than the ambient Python
3.10.6. The Work/Codex PATH contains its normal broker/runtime entries, so it is not an
authenticity-neutral Context B PATH; however, the evidence contains no Tcl-specific PATH
forcing, startup wrapper, environment injection, or copied script directory.

`init.tcl` exists at:

```text
.et096\python3147full\tcl\tcl9.0\tcl_library\init.tcl
```

The target also has `DLLs\\_tkinter.pyd`, `tcl90.dll`, and `tcl9tk90.dll`. The recorded
failure searched the parent path `.et096\\python3147full\\tcl\\tcl9.0`, whereas the
script file is one level deeper in `tcl_library`. This proves a layout/resolution mismatch in
the observed context; it does not prove that `init.tcl` is missing from disk.

## 6. Import and Tcl gates

ET-099 records `import _tkinter` and `import tkinter` as PASS. That only establishes module
importability. ET-099 itself does not retain the exact command. The closest preserved exact
same-target reproduction command is in IR-155:

```powershell
& '.\.et098\venv\Scripts\python.exe' -c "import tkinter; t=tkinter.Tcl(); print(t.eval('info patchlevel'))"
```

ET-099's summary independently records `_tkinter.TclError: Cannot find a usable init.tcl` for
the parent `tcl9.0` directory, with exit code `1`. Consequently there is no qualified `info
patchlevel`, `info library`, `tkinter.Tk()` create/update/destroy, or clean process-return result.

**Observation O-1:** `evidence/et-099` contains only `repository-baseline.txt`,
`native-context-b-runtime.txt`, and `installation-layout.txt`. These summaries preserve the
reported command outcome, but not a complete command transcript or separate stdout/stderr
files. This weakens replayability, but does not undermine the conservative stop decision.

## 7. Causality, product, packaging, and security boundaries

The strongest supported classification is an **unqualified Context A source-runtime
installation-layout / resource-resolution issue**. Evidence is insufficient to distinguish,
or formally generalize, an installation defect, venv/base linkage defect, or broader CPython
distribution defect in genuine native Context B. Remediation is therefore not authorized.

No evidence supports a WAR Pro business-logic defect, application product defect, or repository
test defect. The failure precedes application startup and PyInstaller execution. ET-099 ran no
PyInstaller build, packaged smoke, full pytest regression, or Grype scan; it establishes neither
PyInstaller 6.22.0 PASS nor FAIL. The ET-096 security matters (`CVE-2026-7210`,
`CVE-2026-15308`, `CVE-2026-3087`) and Grype JSON-integrity gates were not revalidated and
remain pending under their own evidence boundaries.

No `.et096`, `.et098`, wheelhouse, historical evidence, product source, tests, Python/Tcl-Tk
installation, or ACL was modified by ET-099. No build, package, release artifact, release note,
Declaration, E3, RR-005, tag, push, publication, or release authorization occurred.

## 8. Findings, decision, and exact next step

| Rank | Finding | Disposition |
|---|---|---|
| P1 | Natural `tkinter.Tcl()` initialization is unqualified: the recorded no-override gate exits 1 before any GUI root can be tested. | Stop remains valid. |
| P1 | ET-099 was performed in Codex/Work Context A, not a human Context B transcript. | Do not generalize the result to Context B. |
| P2 | The observed `init.tcl` depth versus searched parent directory is a credible resource-resolution lead, not a proven installation defect. | Diagnose only after Context B reproduction if it also fails. |
| P2 | Raw ET-099 evidence lacks separate command/stdout/stderr capture. | Preserve the gap; require complete captures next time. |

**Final decision: Approved with Observation.** This approves only the credibility of
ET-099's **Stopped / not qualified** conclusion and its refusal to represent a Work-terminal
result as Context B. It does not approve an installation-defect claim, remediation, PyInstaller
qualification, security clearance, or release action.

The next work item should be freshly numbered **ET-100 — Native Human-Executed Context B
Tcl/Tk Source-Runtime Reproduction**. It must be a narrow, read-only diagnostic: authenticate
the human non-elevated context; capture Python/Tcl-Tk identity, overrides, relevant PATH and
`init.tcl` location; retain exact commands, stdout, stderr, and exit codes for `_tkinter`,
`tkinter`, `tkinter.Tcl()`/`info library`, and `tkinter.Tk()` create/update/destroy; and record
clean process return. It must not remediate Tcl/Tk, alter environment variables, change Python
or venv, build with PyInstaller, run regression/security work, or perform release/Git closure
actions. A Context B pass would classify the present issue as context-specific resource
resolution; a Context B reproduction of the same failure would justify a separate,
authorization-required installation-integrity investigation.

This IR-157 review artifact is intentionally left uncommitted. No ACL workaround or elevation
was used to create Git closure.
