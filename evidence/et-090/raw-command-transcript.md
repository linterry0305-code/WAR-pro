# ET-090 Raw Evidence Index

Captured on 2026-08-12 in the repository worktree. The complete captured pytest stdout is retained in `full-regression.stdout.txt`; stderr is retained in `full-regression.stderr.txt`; command, environment, exit code, and timing are in `full-regression.metadata.json`; the ordinary filesystem preflight is in `preflight.json`.

## Repository baseline

```text
ROOT=C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill
BRANCH=main
HEAD=5d1deda925cedeeadd080878910e274dfd98ca24
PARENT=d547c91a5358f83f3e2101dac83df2cad4c007d4
SUBJECT=docs(ir-146): independently review et-089 mitigation evaluation
ORIGIN_MAIN=e8e906ec94ffb15f0606f0400c67a2b3685e8c35
AHEAD_BEHIND=117 0
TAGS=v0.1.0,v0.2.0
WORKTREES=1
STATUS=pre-existing untracked wheelhouse/ only
GIT_DIFF_CHECK=clean
```

`wheelhouse/` was not read or changed.

## Identity and runtime

```text
OS=Windows-11-10.0.26200-SP0
USER=林豐穎
PROCESS_IDENTITY=MSI\林豐穎
PYTHON=3.14.2
PYTHON_EXECUTABLE=.venv\Scripts\python.exe
PYTEST=9.1.1
TEMP=C:\tmp
TMP=C:\tmp
```

## Ordinary filesystem preflight

```text
fresh create=ok
write/read=ok
list=1
delete=ok
```

This probe passed, but it does not qualify pytest's restricted temporary-directory lifecycle.

## Full regression command

```text
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

Captured result:

```text
445 passed, 6 skipped, 2 warnings, 121 errors in 37.37s
EXIT_CODE=1
```

The complete stdout is intentionally retained as the raw artifact. The first material failure is:

```text
pytest tmp_path fixture setup
  -> TempPathFactory.getbasetemp()
  -> make_numbered_dir_with_cleanup()
  -> find_prefixed()
  -> os.scandir(C:\tmp\pytest-of-林豐穎)
  -> PermissionError: [WinError 5] 存取被拒。
```

The failure occurs before affected test bodies and is therefore an execution-environment/setup result, not 121 product assertion failures. No pytest session-finish cleanup error was observed in this default run because setup failed first; the run nevertheless fails the clean-session and complete-regression qualification criteria.

## Repeatability control

An independent second invocation of the same governed command in a fresh process produced the same counts and exit code:

```text
445 passed, 6 skipped, 2 warnings, 121 errors in 38.37s
EXIT_CODE=1
```

## Boundary

No ACL, ownership, inheritance, privilege, Python, pytest, product, test, configuration, dependency, packaging, release, tag, push, or publication mutation was performed. No inaccessible evidence directory was deleted or remediated.
