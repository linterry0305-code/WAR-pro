# ET-103 Candidate A Human Context B script — static safety review

Date: 2026-08-13. Scope: static review only; the script was not run.

## Interpretation correction

The earlier statement that the request required Administrator elevation was an interpretation error caused by mojibake in the first attachment read. Rereading Section A as UTF-8 shows the opposite: the process must be non-elevated and must fail closed if elevated. This agrees with ET-103's required “normal (non-Administrator) Windows PowerShell Context B” and its elevation prohibition. No formal governance document was changed.

## Required pre-execution corrections incorporated

1. **Failure-path and final evidence:** The only `pymanager install` invocation is inside `try/finally`. Once its attempt flag is set, `finally` always captures post-materialization Registry, process-PATH, and protected-tree evidence. A second outer `try/finally` always captures final invariants after runtime identity and filesystem-only Tcl/Tk inspection, including when those later gates throw. Success requires `Before == Final` for every invariant; incomplete capture fails closed.
2. **Manager identity binding:** `Get-Command pymanager` is retained only as ancillary environment evidence. The executable actually used for `--version` and materialization is constructed from the verified `PythonSoftwareFoundation.PythonManager` AppX package's `PackageFamilyName` under the current user's WindowsApps directory. The package-family-specific alias must exist, and the package name/publisher/full name/family name/install location are retained. `py.exe` is never consulted.
3. **Manifest exact bytes / TOCTOU:** `WebClient.DownloadFile` writes the official HTTP response directly to the eventual local evidence file. The script reads and hashes that exact on-disk byte stream, parses JSON from those bytes, validates ID/version/ZIP URI/payload SHA-256, verifies the on-disk file hash has not changed, and passes that same path to `pymanager --source`. The formal ET-103 evidence still does not pre-pin the whole manifest document's SHA-256; the script records it at execution and does not claim stronger supply-chain proof.
4. **Protected trees:** `.et096`, `.et098`, and `.et102` are inventoried recursively. Every regular file contributes its relative path, byte length, and SHA-256 to a deterministic tree digest. Directory/file reparse points are recorded but not traversed. Last-access timestamps are not collected or compared.
5. **Registry scope:** ET-103 expressly requires HKCU `Software\\Python\\PythonCore\\3.14` plus observable Manager metadata. The script preserves that minimum and expands observation, read-only, to HKCU/HKLM Registry32 and Registry64 views of `PythonCore\\3.14`, `PyManager`, and the default policy key `Software\\Policies\\Python\\PyManager`. This expansion does not assert coverage of an administrator-customized alternative Manager registry root.
6. **Tcl/Tk payload inspection:** ET-103 requires presence-only inspection. ET-099–ET-101 evidence identifies Tcl/Tk 9 and DLL names such as `tcl90.dll` / `tcl9tk90.dll`; the script therefore discovers matching DLLs and `init.tcl`/`tk.tcl` paths dynamically beneath the exact target rather than assuming Tcl 8.6. It never imports `tkinter`, creates `Tcl()`/`Tk()`, or starts a GUI.

## Redirected process-output capture

`Invoke-CapturedProcess` starts asynchronous `ReadToEndAsync()` operations for both redirected stdout and stderr immediately after process start. It then waits for process exit and waits for both read tasks before reading their results. Because both pipes are drained concurrently, neither stream depends on the other stream being read first; stdout and stderr are retained completely before the function returns. `UseShellExecute` remains `false`, process-start failure still throws, and caller exceptions still flow into the existing materialization and outer execution `try/finally` structures. Therefore a process-capture failure cannot bypass post-materialization or final invariant snapshots.

## Revision 4 — Windows PowerShell 5.1 compatibility correction

The retained Human Context B run `context-b-20260813-092001-623` failed before materialization with `CommandNotFoundException` for `if`. The causal source was an `if` statement embedded within an array expression passed to `Queue.Enqueue`. The script now uses statement-based assignment before enqueueing. The same static audit removed every other expression-context `if` pattern: directory kind selection, invariant equality selection, and Tcl/Tk payload array construction all now use explicit preceding assignments and ordinary `if` statements. Parser acceptance alone is not treated as proof of Windows PowerShell 5.1 execution semantics; the audit requires zero matches for `(if (...)`, `@((if`, or `$(if` patterns.

The retained failed-run evidence shows Context B, repository baseline, protected-tree-before, Manager identity, manifest pin, and the downloaded local manifest; it contains no Registry/PATH-before snapshot, no `materialization-command.json`, and no Candidate A target. Its classification is therefore **PRE_MATERIALIZATION_SCRIPT_RUNTIME_FAILURE**, not a materialization attempt or materialization-gate failure. The downloaded manifest remains retained as pre-materialization evidence and is not removed.

## Static findings

- The script allows only native Windows PowerShell 5.x Desktop with a non-Administrator token. It has no UAC request, `RunAs`, self-relaunch, Registry write, PATH assignment, MSI/traditional-installer, `py.exe`, delete, reset, stash, clean, or repair path.
- It binds `main`, HEAD `4595e1cee428a4810bf5b064fb46c3e9c432a68e`, and a clean tracked worktree before it creates execution evidence or attempts materialization. It rejects a pre-existing Candidate A target.
- The sole materialization action uses explicit `pymanager`, the exact local copy of the verified release manifest, `--by-id pythoncore-3.14-64`, and the authorized isolated target. Runtime identity uses only `<target>\python.exe`, never PATH resolution.
- The script cannot autonomously classify Tcl/Tk, CPython, WAR Pro, release readiness, or governance closure. Its highest success classification is `MATERIALIZATION_EVIDENCE_COMPLETE` with an explicit Tcl/Tk limitation.

## Remaining static limitations

- A static review cannot prove a future user is genuinely Human Context B or that a non-elevated token has no unusual local entitlement. The script can only inspect the token presented to it.
- `pymanager --source=<local manifest path>` is supported by the official offline-index documentation, but a real Context B invocation is still required to prove behavior with this one-file release manifest and the local Manager version. Likewise, the package-family-specific alias layout must be proven on the executor's Windows configuration.
- Network TLS, App Execution Alias resolution, AppX package APIs, Registry readability, recursive inventory readability, and Python Install Manager behavior remain fail-closed runtime prerequisites. No failed prerequisite is remediated by this script.
