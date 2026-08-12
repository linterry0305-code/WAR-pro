# ET-088 Raw Diagnostic Command Transcript

All commands ran on 2026-08-12. Paths were fresh and unique. No ACL, owner, product, test, pytest, or release mutation was made.

## Identity and environment

```text
Python 3.14.2
pytest 9.1.1
TEMP=C:\tmp
TMP=C:\tmp
LOCALAPPDATA=C:\Users\林豐穎\AppData\Local
```

## Installed pytest 9.1.1 source facts

```text
TempPathFactory.getbasetemp(), supplied --basetemp path:
if basetemp.exists():
    rm_rf(basetemp)
basetemp.mkdir(mode=0o700)
basetemp = basetemp.resolve()

pytest_sessionfinish:
if basetemp.is_dir():
    cleanup_dead_symlinks(basetemp)

cleanup_dead_symlinks:
for left_dir in root.iterdir():
    if left_dir.is_symlink(): ...
```

## C:\tmp parent and child observations

```text
C:\tmp: Directory; no LinkType / reparse point
C:\tmp ACL includes the active-user SID Modify, Administrators FullControl,
SYSTEM FullControl, Users Read/Execute, and Authenticated Users Modify.

C:\tmp\ir144-20260812-a1r: Directory; LinkType empty; icacls failed: Access is denied.
C:\tmp\ir144-20260812-a2r: Directory; LinkType empty; icacls failed: Access is denied.
fsutil reparsepoint query C:\tmp: Error 4390 (not a reparse point).
fsutil reparsepoint query child: Error 5 (access denied).
```

## Instrumented neutral external reproduction (C3)

```text
BASE=C:\Users\林豐穎\.codex\visualizations\2026\08\12\019ff43b-9bf0-75c1-919d-08990424ec5d\et088-neutral-c3
PRE_READ_WRITE_DELETE=ok
START=2026-08-12T12:43:18.5131670+08:00
COMMAND=.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider -p basetemp_probe_plugin --basetemp <BASE>
ET088_BASETEMP_PROBE phase=sessionstart nodeid=<session> state=PermissionError errno=13 winerror=5: [WinError 5] Access is denied: '<BASE>'
[test progress reached 100%; no normal pytest terminal summary]
Traceback ... _pytest.tmpdir.pytest_sessionfinish()
  cleanup_dead_symlinks(basetemp)
  for left_dir in root.iterdir()
  with os.scandir(root_dir) as scandir_it:
PermissionError: [WinError 5] Access is denied: '<BASE>'
EXIT_CODE=1
END=2026-08-12T12:43:53.8608689+08:00
POST_EXISTS=True
POST_ITEMS=unavailable
POST_ERROR=System.UnauthorizedAccessException: Access to the path '<BASE>' is denied.
icacls <BASE>: Successfully processed 0 files; Failed processing 1 files.
```

The diagnostic plugin begins at `pytest_sessionstart`; its first probe was already denied. The failure therefore predates test execution. Its source is `basetemp_probe_plugin.py` in this evidence directory and it only calls `os.scandir` and writes state transitions to stdout.

## Cross-process control

```text
P1, created by PowerShell with normal inherited permissions: PowerShell list=1.
p1_python_scan ok 1
p2_python_create_scan ok 1
PYTHON_EXIT=0
P1_POWERSHELL_AFTER=ok 1
P2_POWERSHELL_AFTER=ok 1
```

Normal Python/PowerShell cross-process creation and listing is therefore not the cause.

## Python 3.14 mode control

```text
mode0700 mkdir_ok
mode0700 PermissionError errno=13 winerror=5 [WinError 5] Access is denied: '<mode0700 path>'
default mkdir_ok
default scandir_ok 0
PYTHON_EXIT=0
MODE0700_POWERSHELL=UnauthorizedAccessException: Access to the path '<mode0700 path>' is denied.
DEFAULT_POWERSHELL=ok 0
```

Read-only elevated DACL query of the `mode0700` directory:

```text
Owner: MSI\林豐穎
SDDL: O:<active user SID>G:<group SID>D:P(A;OICI;FA;;;OW)(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)
OWNER RIGHTS Allow FullControl
NT AUTHORITY\SYSTEM Allow FullControl
BUILTIN\Administrators Allow FullControl
```

The created directory has a protected DACL and no inherited `CodexSandboxUsers` access ACE. A normal-default-mode sibling retains inherited access and is listable.

## Process and interference checks

```text
No python, pythonw, or pytest process remained after the runs.
MsMpEng and SearchIndexer were present as ordinary system processes.
No handle-inspection utility was available in the environment; no lock or process evidence ties either process to a failing directory.
```
