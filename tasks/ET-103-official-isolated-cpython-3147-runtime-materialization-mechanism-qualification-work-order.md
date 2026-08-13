# ET-103 Official Isolated CPython 3.14.7 Runtime Materialization Mechanism Qualification — Work Order

| Field | Value |
|---|---|
| Date | 2026-08-13 |
| Predecessor | ET-102 stopped at the clean-runtime materialization gate; IR-160 Approved with Observation at current ancestry |
| Purpose | Qualify an official, isolated, non-destructive mechanism to materialize exactly CPython 3.14.7 for a later Tcl/Tk-only source-runtime qualification. |
| Required execution context | Native, human-executed, normal (non-Administrator) Windows PowerShell Context B. Codex/Work Context A cannot supply final execution evidence. |
| Authorized target | New `.et103\\candidate-a\\python3147` only. The target must be absent before execution. |
| Review | Organization-Independent Review pending |

## 1. Preconditions and preservation

Capture repository root, branch, HEAD, parent, subject, `origin/main`, ahead/behind, tags, worktrees, `git status --short`, tracked staged/unstaged diffs, and `git diff --check`. Stop if the branch is not `main`, HEAD is not `4595e1cee428a4810bf5b064fb46c3e9c432a68e`, tracked drift exists, or the predecessor chain cannot be reconstructed.

Read ET-102, IR-160, ET-101, IR-159, relevant `evidence/et-102`, the retained Burn/MSI logs, and the read-only Registry observation. Preserve `.et096`, `.et098`, `.et102`, ET-099 through ET-102 evidence, existing Python registrations, installer caches, and all historical runtime trees. Do not edit, remove, repair, uninstall, copy from, or reuse them.

ET-103 is the next available execution-test identifier. This Work Order must be present before any target materialization action.

## 2. Scope and exclusions

This work qualifies a **materialization mechanism only**. It does not qualify Tcl/Tk, PyInstaller, WAR Pro, regression tests, security, release, or the traditional MSI/Burn installer route. It must not invoke the traditional installer, its cached MSI payloads, direct MSI extraction, maintenance/Modify/Repair, ProductCode spoofing, uninstallation, Registry edits, ACL changes, PATH changes, elevation, or Tcl/Tk environment overrides.

Before and after any candidate execution, capture read-only values under `HKCU\\Software\\Python\\PythonCore\\3.14` and any Install Manager metadata that is observable without changing it. A candidate is invalid if it changes existing PythonCore registration or depends on the existing MSI/Burn registration.

## 3. Official-source and version rules

Use primary Python sources only:

- Python 3.14 Windows documentation: `https://docs.python.org/3.14/using/windows.html`
- Python 3.14.7 release page: `https://www.python.org/downloads/release/python-3147/`
- Python 3.14.7 FTP assets: `https://www.python.org/ftp/python/3.14.7/`
- CPython source/official installer metadata when needed.

The version is pinned to **CPython 3.14.7**. A `3.14` alias is insufficient unless the online catalog evidence proves that it resolves to 3.14.7 at execution time. Retain the exact command, executable identity, version, package/catalog identity, source URI or catalog provenance, timestamp, stdout, stderr, and exit code.

## 4. Candidates and ranking

### Candidate A — Python Install Manager targeted extraction

Use the official Python Install Manager command, preferring unambiguous `pymanager` over `py` until `py` is positively identified as the Install Manager. Subject to exact command-help confirmation, the intended form is:

```text
pymanager install --source=https://www.python.org/ftp/python/3.14.7/windows-3.14.7.json --target=<repository>\\.et103\\candidate-a\\python3147 --by-id pythoncore-3.14-64
```

Official Windows documentation states that `py install --target=<PATH> <TAG>` extracts a runtime into the target, does not register it with `py`, and does not create Start-menu or other shortcuts. The release-specific official manifest identifies `pythoncore-3.14-64`, `sort-version` `3.14.7`, the AMD64 ZIP URI, and its SHA-256; using that manifest as `--source` plus `--by-id` prevents a moving `3.14` alias from selecting a later release. This is the preferred candidate if it is executable by direct `python.exe` and preserves the before/after registry observation.

### Candidate B — Install Manager embedded distribution target

Investigate the official `3.14-embed` tag only as a separate targeted extraction candidate. It is not presumed suitable: official documentation describes embeddable distributions as minimal packages for embedding. It is **not** a Tcl/Tk source-runtime qualification base unless inspection demonstrates the required Tcl/Tk payload; no Tcl/Tk gate is authorized in this ET.

### Candidate C — other official isolated mechanism

Only an official documented extraction/target mechanism may be considered. Traditional installer and MSI extraction techniques are excluded. If no such mechanism qualifies, stop without altering existing installations or Registry state.

## 5. Context B execution protocol

The human executor must run the approved candidate from a normal, non-Administrator Windows PowerShell in the repository root. Before execution, verify target absence, `TCL_LIBRARY` and `TK_LIBRARY` unset, no PATH change, and capture the existing Registry state. Do not create a venv.

After a successful candidate extraction, run only the minimal identity smoke using the exact target `python.exe`: `python --version`, architecture, `sys.executable`, `sys.prefix`, and `sys.base_prefix`. Inspect read-only presence of `_tkinter.pyd`, Tcl/Tk DLLs, `tcl` tree, `init.tcl`, and `tk.tcl`. Do **not** import `tkinter`, create `Tcl()`, or create `Tk()` in ET-103.

## 6. Decision criteria and stop conditions

| Criterion | Qualified requirement |
|---|---|
| Official mechanism | Documented Python Install Manager or other official supported mechanism |
| Pin | Exact 3.14.7 catalog/package and target `python --version` |
| Isolation | New target only; no `.et096`, `.et098`, or `.et102` runtime dependency |
| Registration | No mutation of existing PythonCore registration; targeted extraction must not register the target |
| Safety | Non-admin, no PATH change, no Tcl/Tk override, no traditional MSI/Burn action |
| Executability | Exact target `python.exe` exists and reports its own target/prefix identity |

Stop and record **Not executable in current context** if native human Context B is unavailable. Stop without remediation on any target collision, ambiguous manager identity, unresolved exact version, registry mutation, non-zero result, or missing target executable. Classify each candidate as Qualified, Qualified with limitation, Not suitable, Failed, or Not executable in current context.

## 7. Evidence, successor, and Git boundary

Create append-only ET-103 evidence only under `evidence/et-103/`; never overwrite historic evidence. The final execution record must cover all requested completion fields, changed files, commit state, OI status, mechanism comparison, and exactly one successor.

If Candidate A qualifies, the exact permitted successor is: **ET-104 Controlled Clean CPython 3.14.7 Tcl/Tk 9 Source-Runtime Qualification Using Qualified Isolated Materialization**. ET-104 may run `_tkinter`, `tkinter.Tcl()`, `info library`, and `tkinter.Tk()` gates under a new Work Order. No tag, push, release, staging, or commit is authorized here.
