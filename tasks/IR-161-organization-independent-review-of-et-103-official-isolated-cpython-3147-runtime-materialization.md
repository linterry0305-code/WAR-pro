# IR-161 Organization-Independent Review of ET-103 Official Isolated CPython 3.14.7 Runtime Materialization

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work | ET-103 Work Order, Execution Record, `evidence/et-103/`, ET-102, and IR-160 |
| Review method | Fresh, read-only reconstruction of repository/Git state, Context B evidence, retained Manager log, and predecessor boundary |
| ET-103 disposition | **Stopped / Not Qualified** |
| Tcl/Tk qualification | **Not executed** |
| Final decision | **Approved with Observation** |
| Authorized action by this review | This append-only IR artifact only; no runtime, Registry, PATH, target, or evidence mutation |

## 1. Independence gate

For this review, all six independence-gate answers are **No**: the reviewer did not author the ET-103 Work Order or Execution Record, author or execute the Candidate A script, supply the Human Context B evidence, conduct the prior forensic/reconciliation work, or continue an author/executor transcript or session. The review began from the retained repository and evidence package.

This is organization-independent in the repository-governance sense. The retained evidence does not independently attest legal or corporate separation between reviewers and prior actors; that scope limitation is the observation supporting the decision below.

## 2. Fresh repository baseline and Git integrity

Fresh inspection found repository root `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`, HEAD `4595e1cee428a4810bf5b064fb46c3e9c432a68e`, parent `ed28c6b8f27e197e94287a3c3bcdae715d67551e`, and subject `docs(ir-160): independently review et-102 runtime materialization`. This is the baseline bound by `repository-baseline.json` (`84DF22FA9D550DBEE1FB011797ECA9BCFE637A11DEE92E9E6285321C39D1DDC1`). HEAD is 133 commits ahead of `origin/main` and has no tracked staged or unstaged drift; fresh `git diff --check`, `git diff --cached --check`, `git show --check HEAD`, and `git fsck --no-dangling` reported no finding.

The worktree contains pre-existing untracked historic evidence and governance material, including ET-091 through ET-103. ET-103's two task files and raw evidence are untracked, append-only material; this is not tracked drift. The target `.et103\candidate-a\python3147` and its `python.exe` are absent on fresh inspection. No ET-103 completion, review, or successor document is committed at HEAD.

## 3. Work Order / Execution Record integrity and predecessor boundary

The Work Order existed before execution and pins the target to `.et103\candidate-a\python3147`, the version to CPython 3.14.7, and Candidate A to Python Install Manager targeted materialization. It explicitly excludes traditional MSI/Burn installation, registry/PATH changes, runtime execution before successful materialization, and all Tcl/Tk functional gates.

The Execution Record is consistent with that Work Order and with ET-102 / IR-160: ET-102 stopped because the traditional MSI/Burn route selected maintenance mode rather than materializing a clean runtime. ET-103 assesses only a different, official Install Manager mechanism. It correctly does not turn an installer, CPython, Tcl/Tk, WAR Pro, or product hypothesis into a defect conclusion.

## 4. Human Context B and pre-materialization failure verification

The authoritative Context B attempt is `evidence/et-103/context-b-20260813-093401-364/`. Its `context.json` hash is `5E6B53C0DF4834BD5EA63C6BD67FAA62E4DAA8A15E83F5B030C798C48DD6189E`; it records native Windows, Windows PowerShell Desktop `5.1.26100.8875`, normal (non-Administrator) execution, and unset `TCL_LIBRARY` / `TK_LIBRARY`. The repository-baseline, Manager identity, manifest pin, command, stdout, and stderr hashes freshly recompute to the values stated in the Execution Record.

The earlier `context-b-20260813-092001-623` directory has context, baseline, Manager identity, manifest, and protected-path preflight evidence, but no Registry/PATH-before capture, materialization command, stdout/stderr, final classification, or target evidence. It therefore supports the separate classification **PRE_MATERIALIZATION_SCRIPT_RUNTIME_FAILURE** and does not constitute an attempted Candidate A materialization.

## 5. Revision 4 materialization attempt and retained Manager log

The approved Revision 4 script hash is `9840270E9AC4052A2A64C605A8F429FEA6620DF8A56944FE74929FC3FF59C3EA`. The actual package-family-specific executable is the Python Software Foundation Python Install Manager alias, package `PythonSoftwareFoundation.PythonManager_26.3.240.0_x64__3847v3x7pw1km`; `--version` returned exit code zero. The recorded command used the retained 3.14.7 release manifest, `--target` at the authorized target, and `--by-id pythoncore-3.14-64`.

The manifest evidence binds package `pythoncore-3.14-64`, `sort-version` `3.14.7`, the AMD64 ZIP URI, and expected SHA-256 `ac1a727a71738e11de80b76e975f9b8a258aea6412bfc31696b929d59c6aafd0`. The Manager returned exit code `1`, with an invocation exception of null. Its output identifies the retained log `C:\tmp\python_install_20260813173725_40996.log`; the fresh log observation confirms path, 4,610-byte size, timestamp, and SHA-256 `432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E`.

The retained log establishes this sequence: it loaded the local manifest; logged `No signature to verify`; selected and began installing Python 3.14.7; began obtaining the exact official AMD64 ZIP; BITS failed with `WinError 12002`; and its WinHTTP fallback reported `winhttp_isconnected: False` followed by `WinError 12007` hostname/address resolution failure. Package selection continued after the signature message, so that message is informational observation only, not a supported failure trigger.

## 6. Technical classification, target, and invariant review

The narrow evidence-supported classification is: **Payload acquisition failed after successful package selection: BITS timed out (`WinError 12002`), followed by WinHTTP hostname/address resolution failure (`WinError 12007`).** This is technically accurate and deliberately does not attribute a product defect.

The authorized target remained absent, including `python.exe`; no partial runtime is evidenced. The before, post-materialization, and final Registry hashes are identical (`166AEA951B487AB158A5B094F79945FF8ED9879A1500D6FE1CFDEDBC670B6B3D`), as are the PATH hashes (`33345F571C536C8E336D672E647268D33746C6A881715400D75A936988273C7C`) and protected-tree hashes (`36442A41F4A55AB2B3D39116861C738FDE12721C0FE8507A43B8EF27C3DFD4A8`). Both invariant comparisons record `registryEqual`, `pathEqual`, and `protectedPathsEqual` as true with no capture errors. Thus the record's preservation conclusion for Registry, process PATH, `.et096`, `.et098`, and `.et102` is supported.

## 7. Tcl/Tk, defect attribution, and offline-index boundary

No `import tkinter`, `tkinter.Tcl()`, `tkinter.Tk()`, Tcl interpreter initialization, or GUI startup was run. **Tcl/Tk functional qualification is Not executed**, not PASS or FAIL, because there was no target runtime to inspect or execute. ET-104 is not authorized.

The evidence does not support a WAR Pro, CPython, Tcl/Tk, traditional-installer, Python Install Manager, python.org service, or payload-integrity defect conclusion. It supports only this machine/context's unsuccessful network payload acquisition through the documented Manager path.

The record's offline observation is sound: a release manifest still points to an online payload, whereas an Install Manager offline bundle has a payload-containing bundle and generated `index.json`. That distinction is not a remediation decision. No offline bundle was created, no payload was downloaded, no manifest was modified, and no materialization was rerun.

## 8. Disposition, governance, and decision

The Work Order's stop vocabulary is applied correctly: **Candidate A: Failed; ET-103: Stopped / Not Qualified; Tcl/Tk: Not executed.** No unsupported success claim appears. The review found no product/test/runtime/Registry/PATH mutation, and no staging, commit, push, tag, or release action attributable to ET-103.

**Decision: Approved with Observation.** The technical evidence, failure classification, preservation evidence, and stop boundary are complete enough to approve the ET-103 record as a non-qualification result. The observation is the absence of independent legal/corporate identity attestation, plus the retained manifest limitation: its full-document SHA-256 was captured after retrieval rather than formally pre-pinned. Neither point changes the failed materialization result or authorizes a successor execution.

The next governance action is to author a separately authorized successor-investigation Work Order, without allocating an ET identifier in this review. It may examine only Python Install Manager payload acquisition, BITS timeout, WinHTTP/DNS resolution, and official release-manifest versus offline-index semantics. It must not run Tcl/Tk gates, retry ET-103, alter the target/Registry/PATH, download payloads, modify manifests, or claim ET-104 authorization. This IR artifact is untracked and uncommitted; no commit was created.
