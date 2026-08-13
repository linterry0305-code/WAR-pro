# ET-103 Execution Record

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Work Order | `tasks/ET-103-official-isolated-cpython-3147-runtime-materialization-mechanism-qualification-work-order.md` |
| Final recommended disposition | **Stopped / Not Qualified.** Candidate A was attempted in native Human Context B but did not materialize the authorized target. |
| Candidate A classification | **Failed** — payload acquisition failed after successful package selection. |
| Tcl/Tk qualification | **Not executed; outside ET-103 scope and blocked by absent target runtime.** |
| Organization-Independent Review | Pending; no closure, release, or successor authorization is recorded here. |

## 1. Fresh repository baseline and predecessor reconstruction

This reconciliation was made against the formal repository root `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`, HEAD `4595e1cee428a4810bf5b064fb46c3e9c432a68e`, parent `ed28c6b8f27e197e94287a3c3bcdae715d67551e`, subject `docs(ir-160): independently review et-102 runtime materialization`. At reconciliation time, tracked staged and unstaged diffs were empty and `git diff --check` passed. The worktree contains pre-existing untracked historical material, including ET-091 through ET-103 evidence and governance files; this record does not alter that raw evidence.

ET-102 stopped because the traditional installer entered maintenance/Modify mode and did not create a clean target. IR-160 approved that Stop with Observation. ET-103 therefore assessed only Candidate A's official Python Install Manager targeted materialization mechanism; it did not qualify Tcl/Tk, PyInstaller, WAR Pro, regressions, security, or release readiness.

## 2. Human Context B execution and evidence binding

The authoritative Human Context B attempt is retained under `evidence/et-103/context-b-20260813-093401-364/`. Its `context.json` SHA-256 is `5E6B53C0DF4834BD5EA63C6BD67FAA62E4DAA8A15E83F5B030C798C48DD6189E`; it records native Windows, Windows PowerShell Desktop `5.1.26100.8875`, user `MSI\林豐穎`, `elevatedAdministrator = false`, and unset `TCL_LIBRARY` / `TK_LIBRARY`.

The execution used the approved Revision 4 script `evidence/et-103/run-native-context-b-candidate-a.ps1`, SHA-256 `9840270E9AC4052A2A64C605A8F429FEA6620DF8A56944FE74929FC3FF59C3EA`. Its repository-baseline evidence (`repository-baseline.json`, SHA-256 `84DF22FA9D550DBEE1FB011797ECA9BCFE637A11DEE92E9E6285321C39D1DDC1`) binds the same root, `main`, HEAD, parent, subject, clean tracked state, and `git diff --check` result.

The earlier `evidence/et-103/context-b-20260813-092001-623/` run remains preserved and distinct. It failed before Registry/PATH-before capture and before `materialization-command.json`; it created no Candidate A target. Its disposition is **PRE_MATERIALIZATION_SCRIPT_RUNTIME_FAILURE**, not a Candidate A materialization attempt.

## 3. Candidate A mechanism, manifest, and Manager identity

`pymanager-identity.json` (SHA-256 `955224927A5238A9A01EDA08DAEC3FE7B54A6DF6F67E5FD9768061967BF9C52D`) binds the actual executable to the package-family-specific App Execution Alias:

```text
C:\Users\林豐穎\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.PythonManager_3847v3x7pw1km\pymanager.exe
```

It records package `PythonSoftwareFoundation.PythonManager_26.3.240.0_x64__3847v3x7pw1km`, publisher `CN=Python Software Foundation, O=Python Software Foundation, L=Beaverton, S=Oregon, C=US`, and `--version` exit code `0`. Legacy `py.exe` was not used.

`manifest-pin.json` (SHA-256 `3CE248C1016D7B4469252861A5E93652CBAA3023A24D44F28C983F3AE9199F11`) and the retained local manifest (`verified-windows-3.14.7.json`, SHA-256 `B70DDA5471DEF7E41E8CAE246FF2394D92FB9B918C381CE2F357649DCAE53008`) bind the official release manifest source `https://www.python.org/ftp/python/3.14.7/windows-3.14.7.json`, exact package `pythoncore-3.14-64`, `sort-version` `3.14.7`, payload URI `https://www.python.org/ftp/python/3.14.7/python-3.14.7-amd64.zip`, and expected payload SHA-256 `ac1a727a71738e11de80b76e975f9b8a258aea6412bfc31696b929d59c6aafd0`. The evidence retains the existing limitation: no full-document manifest SHA-256 was formally pre-pinned before execution.

## 4. Materialization attempt and retained Manager log

`materialization-command.json` (SHA-256 `B483921B0162C017AE2AB387FF0E97286616A250061DB38E050EC16489D55577`) records the exact command arguments:

```text
install
--source=C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill\evidence\et-103\context-b-20260813-093401-364\verified-windows-3.14.7.json
--target=C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill\.et103\candidate-a\python3147
--by-id
pythoncore-3.14-64
```

The Manager invocation exception is null and the process exit code is `1`. The retained command stdout (`materialization.stdout.txt`, SHA-256 `110AD4BE1D3DA0D9FB8A4529D02C96F039DE776616DA4B744EB4A0B3AA01805E`) is `Downloading: .................|`. Its stderr (`materialization.stderr.txt`, SHA-256 `8F8D0A58E3EAA9D6FBAF72B8D23D9CCFC7F2D365B589BD83B3927258C422676D`) names retained Manager log `C:\tmp\python_install_20260813173725_40996.log`.

The original retained Manager log is `C:\tmp\python_install_20260813173725_40996.log`. It is 4,610 bytes with SHA-256 `432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E`. A byte-for-byte repository-local retained copy is Git-bound at `evidence/et-103/python-install-manager-20260813173725-40996.log`, with the same byte length and SHA-256; no transcoding, newline conversion, or transcription was performed. That copy is the raw Git-bound evidence for the detailed BITS `WinError 12002` / WinHTTP `WinError 12007` attribution. Its relevant control flow is: the Manager fetched the local manifest, logged `No signature to verify`, stored that file as the source of the package, selected and began installing Python 3.14.7, then began acquisition of the exact official AMD64 ZIP URI. BITS timed out with `WinError 12002`; the fallback WinHTTP path reported `winhttp_isconnected: False` and failed hostname/address resolution with `WinError 12007`.

**Root-cause wording:** **Payload acquisition failed after successful package selection: BITS timed out (`WinError 12002`), followed by WinHTTP hostname/address resolution failure (`WinError 12007`).** `No signature to verify` is recorded only as an observed informational message: the log shows that package selection and subsequent payload acquisition continued after it. The evidence does not support a CPython, Tcl/Tk, WAR Pro, Python Install Manager, python.org, payload-integrity, or official-installer defect conclusion.

The authorized target `.et103\candidate-a\python3147` was absent after the attempt, as was its `python.exe`. Therefore runtime identity and payload-presence inspection could not run.

## 5. Preservation and invariant evidence

The process preserved all authorized invariants. SHA-256 values of `registry-before.json`, `registry-post-materialization.json`, and `registry-final.json` are all `166AEA951B487AB158A5B094F79945FF8ED9879A1500D6FE1CFDEDBC670B6B3D`. SHA-256 values of `path-before.txt`, `path-post-materialization.txt`, and `path-final.txt` are all `33345F571C536C8E336D672E647268D33746C6A881715400D75A936988273C7C`. SHA-256 values of `protected-paths-before.json`, `protected-paths-post-materialization.json`, and `protected-paths-final.json` are all `36442A41F4A55AB2B3D39116861C738FDE12721C0FE8507A43B8EF27C3DFD4A8`.

`invariant-comparison-post-materialization.json` (SHA-256 `5FA94B405BCF302484D81AFB761D80C5509C1537F2EBCB4A27123041B1E31E14`) and `invariant-comparison-final.json` (SHA-256 `C75309D14B19E9A29189AEED568BBB2E61770386714C4EFFD68455F1A561A86F`) both record `registryEqual = true`, `pathEqual = true`, `protectedPathsEqual = true`, and empty `captureErrors`. No Registry mutation, process PATH mutation, or `.et096` / `.et098` / `.et102` protected-tree change was observed.

## 6. Offline-source observation and disposition

The official Python Install Manager offline workflow uses `py install --download=<PATH>` to create a bundle containing packages and an `index.json`, then uses the local `index.json` as `--source`. This attempt instead used a preserved release manifest that still referenced an online ZIP payload URI. That distinction is an observation only: it does not authorize an offline bundle, manifest modification, retry, or any replacement mechanism.

Under ET-103's stop conditions, the non-zero result and absent target require the Candidate A classification **Failed** and ET-103 disposition **Stopped / Not Qualified**. This record does not declare ET-103 successful or closed; it does not declare Tcl/Tk PASS or FAIL; it does not authorize ET-104, any successor, release, staging, commit, push, tag, or release.

## 7. Review and successor handling

The recommended Organization-Independent Review scope is to verify: Human Context B authenticity and baseline binding; script/evidence hash binding; exact Manager, manifest, package, target, command, stdout/stderr, exit-code, and retained-log chain; absence of target; preservation invariants; separation of the earlier pre-materialization script failure; and the narrow payload-acquisition classification.

A future **successor investigation candidate** may examine Python Install Manager payload-acquisition failure, BITS / WinHTTP / DNS-resolution evidence, and release-manifest versus offline-index semantics. No successor Work Order or ET identifier is created or allocated by this record.
