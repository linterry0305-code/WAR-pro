# ET-026 S2 — Manifest, Wheelhouse Build, and Offline Install Record

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-026-S2-RECORD |
| Version | 1.0.0 |
| Status | S2 completed — awaiting authorization for S3 |
| Date of execution | 2026-07-22 |
| Owner | Chief Architect |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe`, erratum `1.0.1-accepted` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |
| Related task | ET-026 stage S2 |
| Related requirements | REQ-11805, REQ-11808 |
| Review | IR-021 |

## Purpose

Record what S2 actually executed: the pre-change safety re-check, the manifest change, the hash-verified wheelhouse build, the offline install, and the post-install verification.

**S3 through S8 were not started.** No module, test, or schema was modified.

## 1. Pre-change safety re-check

Performed **before** any file was written or any artifact downloaded. Any advisory, version mismatch, hash mismatch, missing wheel, extra dependency, or closure drift would have stopped S2.

### 1.1 Advisory re-check, 2026-07-22

| Package | Pin | OSV (`PyPI`) | GitHub Advisory (`pip`) |
|---|---|---|---|
| `jsonschema` | 4.26.0 | 0 | 0 |
| `attrs` | 26.1.0 | 0 | 0 |
| `jsonschema-specifications` | 2025.9.1 | 0 | 0 |
| `referencing` | 0.37.0 | 0 | 0 |
| `rpds-py` | 2026.6.3 | 0 | 0 |
| `typing-extensions` | 4.16.0 | 0 | 0 |
| `rfc3339-validator` | 0.1.4 | 0 | 0 |
| `six` | 1.17.0 | 0 | 0 |

Control group, proving the queries were live: OSV returned 38 advisories for `urllib3`; the GitHub Advisory Database returned 19. **No new advisory was found, so S2 was cleared to proceed.**

As in S1, an empty result is **not** a statement of zero risk. It means no advisory is recorded in those two databases, for those exact versions, on 2026-07-22.

### 1.2 Hash and closure drift check against the S1 record

All twelve artifacts required for the Windows `win_amd64` CPython 3.11 to 3.15 targets were re-read from official PyPI and compared to the hashes recorded in S1.

**Result: 12 of 12 MATCH, 0 drift, none yanked.**

Declared runtime dependencies were also re-read and are unchanged from S1: `jsonschema` requires `attrs`, `jsonschema-specifications`, `referencing`, `rpds-py`; `referencing` requires `attrs`, `rpds-py`, and `typing-extensions` on `python_version < "3.13"`; `jsonschema-specifications` requires `referencing`; `rfc3339-validator` requires `six`; the rest declare nothing. The closure remains complete and self-consistent, with **no extra dependency and no drift**.

## 2. Artifacts created

| Path | Purpose | Git state |
|---|---|---|
| `requirements-et026.txt` | Hash-pinned requirements used for both the wheelhouse download and the offline install | **Version controlled** — committed as the S2 reproducible install artifact |
| `wheelhouse/` | 12 wheels, built locally | **Untracked local binary artifact** — never staged, never committed |
| `pyproject.toml` | `[project.dependencies]` declared | Modified, tracked |

**Naming and location rationale.** The project had no prior convention for a requirements artifact: there was no `requirements*.txt`, no lockfile, and no `constraints` file anywhere in the repository. The minimal auditable choice is a single file at the repository root, next to `pyproject.toml`, named for the task that owns it: `requirements-et026.txt`. The wheelhouse was placed at `wheelhouse/` as the S2 authorization permits.

**`requirements-et026.txt` is version controlled** because it is the auditable, hash-pinned specification that makes the S2 install reproducible: it fixes every package, every version, and every accepted artifact hash. **It is not a lockfile policy.** It is a task-scoped install artifact for ET-026 only; project lockfile policy remains `TBD` under DR-002-G normative statement 4 and is a Gate 3 decision that S2 does not make.

**`wheelhouse/` stays on the local machine and is not committed.** It holds about 1.3 MB of platform-specific binary wheels that are fully reconstructible from `requirements-et026.txt` and official PyPI, so committing them would add binary weight without adding auditability. **`.gitignore` was deliberately not modified**, so `wheelhouse/` remains visible as the single untracked entry in `git status` rather than being silently hidden.

## 3. Manifest change

`pyproject.toml` gained a `[project.dependencies]` list containing exactly the eight approved packages at their approved pins, with the `typing-extensions` environment marker preserved. A comment block records the governing decision, the prohibition on both `format` extras, and why `rfc3339-validator` is declared directly.

Nothing else in `pyproject.toml` changed. `requires-python` remains `>=3.11`, and `[tool.pytest.ini_options]` is untouched.

## 4. Wheelhouse build

### 4.1 Commands executed

Run once per target CPython minor, from the repository root:

```
.venv\Scripts\python.exe -m pip download ^
    --only-binary=:all: ^
    --require-hashes ^
    --index-url https://pypi.org/simple ^
    --platform win_amd64 ^
    --python-version <3.11|3.12|3.13|3.14|3.15> ^
    --abi <cp311|cp312|cp313|cp314|cp315> ^
    --dest wheelhouse ^
    -r requirements-et026.txt
```

All five invocations returned exit code 0.

### 4.2 Finding: pip evaluates environment markers against the running interpreter

Every one of the five runs emitted:

```
Ignoring typing-extensions: markers 'python_version < "3.13"' don't match your environment
```

including the runs that passed `--python-version 3.11` and `--python-version 3.12`. pip evaluated the marker against the **running** interpreter, which is 3.14, rather than against the requested target. The consequence was a wheelhouse that would have been **incomplete for the CPython 3.11 and 3.12 targets**.

This is a pip behaviour, not a closure drift: `typing-extensions==4.16.0` is an approved closure member, its wheel is pure-Python, and its recorded hash was unchanged.

**Resolution, with no control relaxed.** `typing-extensions==4.16.0` was downloaded in a separate invocation using **the same controls**: exact version, `--require-hashes`, `--only-binary=:all:`, and the single official PyPI index. The only difference was a temporary requirements file, held outside the repository and deleted afterwards, whose sole content was the marker-free pinned line:

```
typing-extensions==4.16.0 \
    --hash=sha256:481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8
```

```
.venv\Scripts\python.exe -m pip download ^
    --only-binary=:all: --require-hashes --index-url https://pypi.org/simple ^
    --platform win_amd64 --python-version 3.12 --abi cp312 ^
    --dest wheelhouse -r <temporary file>
```

No hash requirement, binary-only requirement, version pin, or single-source requirement was weakened at any point. Anyone rebuilding the wheelhouse on a Python 3.13 or later host must repeat this second invocation; that instruction belongs in whatever operational documentation S8 produces.

### 4.3 Wheelhouse contents, byte-level SHA-256

Every hash below was **computed from the downloaded bytes** with `Get-FileHash -Algorithm SHA256`, not read from metadata. All twelve match the S1 record.

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| `attrs-26.1.0-py3-none-any.whl` | 67548 | `c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309` | MATCH |
| `jsonschema-4.26.0-py3-none-any.whl` | 90630 | `d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce` | MATCH |
| `jsonschema_specifications-2025.9.1-py3-none-any.whl` | 18437 | `98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe` | MATCH |
| `referencing-0.37.0-py3-none-any.whl` | 26766 | `381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231` | MATCH |
| `rfc3339_validator-0.1.4-py2.py3-none-any.whl` | 3490 | `24f6ec1eda14ef823da9e36ec7113124b39c04d50a4d3d3a3c2859577e7791fa` | MATCH |
| `rpds_py-2026.6.3-cp311-cp311-win_amd64.whl` | 223219 | `2c54a076ca4d370980ab57bc0e31df57bbe8d41340436a90ef8b1219a3cbb127` | MATCH |
| `rpds_py-2026.6.3-cp312-cp312-win_amd64.whl` | 220394 | `2c958bf94822e9290a40aaf2a822d4bc5c88099093e3948ad6c571eca9272e5f` | MATCH |
| `rpds_py-2026.6.3-cp313-cp313-win_amd64.whl` | 219454 | `9250a9a0a6fd4648b3f868da8d91a4c52b5811a62df58e753d50ae4454a36f80` | MATCH |
| `rpds_py-2026.6.3-cp314-cp314-win_amd64.whl` | 220380 | `0be972be84cfcaf46c8c6edf690ca0f154ac17babf1f6a955a51579b34ad2dc5` | MATCH |
| `rpds_py-2026.6.3-cp315-cp315-win_amd64.whl` | 220430 | `67e3a721ffc5d8d2210d3671872298c4a84e4b8035cfe42ffd7cde35d772b146` | MATCH |
| `six-1.17.0-py2.py3-none-any.whl` | 11050 | `4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274` | MATCH |
| `typing_extensions-4.16.0-py3-none-any.whl` | 45571 | `481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8` | MATCH |

| Summary | Value |
|---|---|
| Files | 12 |
| Total size | 1,367,369 bytes, about 1,335 KB |
| Hash problems | 0 |
| Source distributions present | **0** |
| Non-wheel files present | **0** |

No `.tar.gz` was downloaded or accepted at any point, which is what `--only-binary=:all:` guarantees and why that control is load-bearing given that `rpds-py` does publish an sdist.

## 5. Offline install

```
.venv\Scripts\python.exe -m pip install ^
    --no-index ^
    --find-links wheelhouse ^
    --require-hashes ^
    -r requirements-et026.txt
```

Exit code 0. `--no-index` guaranteed no network resolution at install time.

pip selected `rpds_py-2026.6.3-cp314-cp314-win_amd64.whl` for the local interpreter and correctly skipped `typing-extensions`, whose marker `python_version < "3.13"` is false on 3.14.

Installed in this step: `six`, `rpds-py`, `attrs`, `rfc3339-validator`, `referencing`, `jsonschema-specifications`, `jsonschema`.

## 6. Post-install verification

| Check | Result |
|---|---|
| `pip check` | **No broken requirements found**, exit 0 |
| Installed total | 14 packages |
| Closure members present | **7 of 7** applicable; `typing-extensions` correctly absent on Python 3.14 |
| Unexpected extra runtime packages | **none** |
| Missing closure members | **none** |
| Pre-existing test tooling retained | `colorama`, `iniconfig`, `packaging`, `pip`, `pluggy`, `Pygments`, `pytest` — unchanged |
| Extras used | **none**; neither `jsonschema[format]` nor `jsonschema[format-nongpl]` |
| `rpds-py` wheel actually installed | `WHEEL` metadata reports `Tag: cp314-cp314-win_amd64`, matching interpreter 3.14.2 on AMD64 |
| `pytest -q` | **116 passed** |

### 6.1 Informational check, not S4 work

To confirm the closure achieves the purpose it was approved for, a read-only probe reported `date-time checker registered: True` on a default `jsonschema.FormatChecker()`. This merely demonstrates that installing `rfc3339-validator` has the intended effect. **No production code was changed and no `FormatChecker` was wired into any validator; that is S4 work and remains unauthorized.**

## 7. Limitations and residual items

| # | Item | Resolution point |
|---|---|---|
| 1 | The wheelhouse covers `win_amd64` only. `win32` and `win_arm64` wheels exist and are recorded in the S1 record but were not downloaded. | Out of current scope |
| 2 | Rebuilding the wheelhouse on a Python 3.13 or later host requires the separate `typing-extensions` invocation described in 4.2, because of the pip marker behaviour. | Operational documentation |
| 3 | Only the CPython 3.14 install path was exercised end to end. The 3.11, 3.12, 3.13, and 3.15 wheels are present and hash-verified but were not installed or executed. | Not planned in ET-026 |
| 4 | `wheelhouse/` is an untracked local binary artifact and is not committed; `.gitignore` is unchanged, so it stays visible in `git status`. Anyone reproducing S2 on another machine must rebuild it from `requirements-et026.txt` per section 4.1, repeating the 4.2 invocation on a Python 3.13 or later host. | Resolved — decided 2026-07-22 |
| 5 | The advisory result is a 2026-07-22 snapshot. | Re-check before any future install |
| 6 | Package source code was not audited; this record covers metadata, integrity, and installation behaviour only. | Not planned |
| 7 | Lockfile policy remains `TBD` under DR-002-G. `requirements-et026.txt` is version controlled as a task-scoped install artifact and **does not** constitute a project lockfile policy. | Gate 3 |

## 8. S2 acceptance against the ET-026 criteria

| ET-026 S2 acceptance item | Result |
|---|---|
| Installation uses exact pins, `--require-hashes`, one official index, and `--only-binary=:all:` | **PASS** — every download and the install used all four; no sdist was accepted |
| Resulting environment contains exactly the closure plus pre-existing test tooling | **PASS** — 14 packages, zero extras, zero missing |
| `requires-python` remains `>=3.11` | **PASS** — unchanged |
| Manifest declares exactly the eight-package closure at approved pins | **PASS** |
| No extras used | **PASS** |
| No extra index URL, no source build, no vendoring | **PASS** |
| No lockfile created as policy | **PASS** — task-scoped artifact only, see limitation 7 |
| `pip check` | **PASS** |
| `pytest -q` | **PASS** — 116 passed |

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial S2 record. Manifest declared, wheelhouse built and hash-verified, offline install completed and verified. S3 through S8 not started. |
| 1.0.1 | 2026-07-22 | Recorded the version-control decision: `requirements-et026.txt` is committed as the reproducible install artifact and is explicitly not a lockfile policy; `wheelhouse/` remains an untracked local binary artifact and `.gitignore` is unchanged. No technical evidence, test figure, closure member, or stage status changed. |
