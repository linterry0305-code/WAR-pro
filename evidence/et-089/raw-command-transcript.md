# ET-089 Raw Evidence Index

The complete raw stdout/stderr and run metadata are retained outside the repository:

`C:\Users\林豐穎\.codex\visualizations\2026\08\12\019ff459-83b8-7071-91eb-83269fa3021a\et-089-evidence\`

## Runs

- `baseline/metadata.txt`, `baseline/combined.txt`: default invocation; exit 1; `445 passed, 6 skipped, 2 warnings, 121 errors`.
- `candidate-a/metadata.txt`, `candidate-a/combined.txt`: explicit external `--basetemp`; exit 1; session-finish `PermissionError: [WinError 5]` at `cleanup_dead_symlinks -> Path.iterdir -> os.scandir`.
- `candidate-b/metadata.txt`, `candidate-b/combined.txt`: external `TEMP/TMP`, no explicit `--basetemp`; exit 1; `445 passed, 6 skipped, 2 warnings, 121 errors`, with `WinError 5` during pytest temporary-path setup.

The inaccessible residual directories are intentionally preserved as evidence. No ACL or ownership operation was performed.
