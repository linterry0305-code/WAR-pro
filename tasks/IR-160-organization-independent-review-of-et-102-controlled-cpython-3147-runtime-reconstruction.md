# IR-160 Organization-Independent Review of ET-102 Controlled CPython 3.14.7 Runtime Reconstruction

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-102 Work Order, Execution Record, `evidence/et-102/`, ET-101, and IR-159 |
| Review method | Fresh, read-only reconstruction of repository, retained evidence, installer logs, Registry observation, and official Python release metadata |
| ET-102 disposition | **Stopped at the clean-runtime materialization gate** |
| Final decision | **Approved with Observation** |
| Authorized action by this review | This new IR artifact only; no runtime, Registry, ACL, installer, or historical-evidence change |

## 1. Independence gate

The reviewer did not author the ET-102 Work Order or Context B script, perform the human execution, interpret the installer or Registry evidence before this review, reconcile the ET-102 Execution Record, determine its Stop disposition, recommend its successor, modify `.et102` or `evidence/et-102`, or continue an ET-102 author/executor transcript. All ten gate answers are **No**; the governance review may proceed.

This evidence cannot establish legal or corporate separation between the reviewer and prior actors. “Organization-independent” is therefore used in the repository-governance sense only; this limitation is the observation supporting the decision below.

## 2. Fresh repository baseline and Git integrity

Fresh inspection found the formal repository root at `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`, and HEAD `ed28c6b8f27e197e94287a3c3bcdae715d67551e`, with parent `0f8f89cdf1dda1787895867a4ec0cc4c90443945` and subject `docs(ir-159): independently review et-101 runtime root cause`. This equals the required ET-102 baseline.

`origin/main` resolves to `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; local `main` is 132 ahead and 0 behind. There are no tags at HEAD and one worktree. The index, tracked unstaged diff, and `git diff --check` are empty. The worktree contains pre-existing untracked historical material, including ET-102; this is not tracked drift. No commit whose subject matches ET-102 exists.

The ET-102 Work Order, ET-102 Execution Record, and `evidence/et-102/` are all untracked. This IR is also an untracked, append-only governance artifact; no staging or commit was attempted.

## 3. Installer provenance and Context B authenticity

The retained provenance JSON records a fresh `Invoke-WebRequest` retrieval from `https://www.python.org/ftp/python/3.14.7/python-3.14.7-amd64.exe`, filename `python-3.14.7-amd64.exe`, and size `33,258,168` bytes. Fresh local hashing of that retained file yields:

```text
9d9eb2709ef81bf5cd30db3c2096bdbc4ea10087c22e62f27d356b36f6ae9649
```

This equals both the retained expected value and the official Python 3.14.7 release page’s Windows x64 installer checksum. The official FTP index also lists that exact filename and byte size. Provenance is sufficient to conclude that the installer artifact is the official CPython 3.14.7 Windows x64 installer.

The Context B capture records a native Windows repository path, user `MSI\林豐穎`, `elevated = false`, and null `TCL_LIBRARY` / `TK_LIBRARY`. The Burn and MSI logs are Windows-native records and their timestamp chronology matches the capture. They support a non-Administrator human Context B execution at the formal root with no Tcl/Tk override. They are retained execution evidence, not independent identity attestation.

## 4. Invocation, registration, and Burn causal chain

The captured command includes all required parameters: `/quiet`, `InstallAllUsers=0`, target `.et102\python3147`, `PrependPath=0`, `AssociateFiles=0`, `Shortcuts=0`, `Include_launcher=0`, and `Include_tcltk=1`. The Burn main log repeats that full command line and records the requested `TargetDir`, so the parameters were received by Burn.

The read-only Registry observation finds `HKCU\Software\Python\PythonCore\3.14\InstallPath` with its default value pointing to the historical `.et096\python3146\` target. No Registry value was changed. The Burn log first detects that historical target, then applies the requested ET-102 `TargetDir`; these are distinct observations, not proof that the requested path became a new installation.

The causal evidence is direct:

| Evidence | Fresh result |
|---|---|
| Existing bundle detection | `WixBundleInstalled = 1` |
| Installation mode | `ActionLikeInstallation = Modify` |
| Installing mode | `ActionLikeInstalling = Updating` |
| Plan | `Plan begin, 58 packages, action: Modify` |
| Component handling | core/exe/Tcl-Tk packages detected present and run from existing Package Cache MSI payloads |
| Requested target | Passed to Burn and MSI as `.et102\python3147` |
| Tcl/Tk MSI final target | Resolves back to historical `.et096\python3146\` |

Thus the exit code `0` proves only that the detected maintenance/Modify transaction completed successfully. It does not prove the ET-102 objective: a second, isolated clean runtime.

## 5. Materialization and Tcl/Tk boundary

Fresh inspection confirms both `.et102\python3147` and `.et102\python3147\python.exe` are absent. ET-102 therefore correctly stopped at the clean-runtime materialization gate.

No runtime identity/layout capture, `_tkinter` import, `tkinter` import, `tkinter.Tcl()`, `info library`, or `tkinter.Tk()` gate was executed. The only formal Tcl/Tk qualification result is **Not executed**. It is neither PASS nor FAIL.

## 6. Classification, boundaries, and preservation

The independent classification is **C: clean-runtime materialization failure caused by existing traditional-installer registration / maintenance mode**. The evidence does not support A (a Tcl/Tk source-runtime failure), B (official installer artifact failure), or D (insufficient evidence).

No evidence supports a WAR Pro product defect, a CPython 3.14.7 defect, an official-installer defect, or a Tcl/Tk defect. The narrow supported conclusion is that this machine’s existing traditional-installer registration prevented that installation route from supplying the requested clean second isolated runtime.

ET-101 / IR-159 remain compatible: the historical `.et096` layout incompatibility is not overturned, while the clean official-runtime natural Tcl/Tk comparison remains pending. The retained record supports that no uninstall, repair, Registry edit, `.et096`/`.et098` change, ACL workaround, Tcl/Tk copy, or repeated installer attempt was performed. No product logic, PyInstaller, pytest, Grype, tag, push, release, or ET-103 action is in scope.

## 7. Evidence integrity and ranked findings

The package contains provenance, Context B capture, installer command/exit-code JSON, empty captured stdout/stderr, Registry observation, Burn main log, three MSI logs, and the failed materialization result. Fresh SHA-256 recomputation matches the Execution Record’s listed hashes for all four retained installer logs; the retained installer hash also matches the official release checksum. The evidence is consistent in timestamp order and is append-only in the reviewed worktree. This review did not alter it.

1. **P1 — Maintenance mode was selected instead of a clean second installation.** `WixBundleInstalled=1`, `Modify`, `Updating`, present packages, cached MSI paths, and Modify plan form a closed causal chain.
2. **P1 — Target materialization failed.** The requested target was passed as an argument, but its `python.exe` was never created; zero exit code is not objective success.
3. **P2 — Tcl/Tk remains unqualified.** The prerequisite runtime did not materialize, so no source-runtime conclusion is available.
4. **P2 — Human execution is supported but not independently identity-attested.** Retained native/context evidence is adequate for this governance record, with the stated limitation.

## 8. Decision and exact successor

**Final decision: Approved with Observation.** The ET-102 Stop disposition is correct, evidence-backed, and preserves the historical environment. The observation is limited to the lack of a retained independent legal/corporate identity attestation; it does not weaken the technical causal conclusion.

> **Exact recommended successor: Official Isolated CPython 3.14.7 Runtime Materialization Mechanism Qualification.**

It may assess and qualify an official supported mechanism that does not depend on the existing MSI/Burn registration, including a Python Install Manager target-install or extraction mechanism if officially supported. It must define source provenance and hash checks, isolation, no-override Tcl/Tk gates, append-only evidence, and non-destructive handling of the historical registration. It must not uninstall existing Python 3.14, delete or edit Registry values, repair or alter `.et096`, modify ACLs, mutate the historical environment, or retry the same traditional-installer method. This review neither creates nor executes that successor.
