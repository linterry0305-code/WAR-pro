# ET-026 S1 — Supply-chain Verification and Wheelhouse Procedure Record

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-026-S1-RECORD |
| Version | 1.0.0 |
| Status | S1 completed — awaiting authorization for S2 |
| Date of verification | 2026-07-22 |
| Owner | Chief Architect |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |
| Related task | ET-026 stage S1 |
| Related requirements | REQ-11805, REQ-11808 |
| Review | IR-021 |

## Purpose

Hold the ET-026 S1 evidence that the ET work-order table cannot structurally contain: per-artifact SHA-256 records, advisory query results, and the designed wheelhouse procedure.

**Nothing in this document was executed.** No package was downloaded, installed, vendored, or built. No wheelhouse was created. `.venv`, `pyproject.toml`, and all code, tests, and schemas are unchanged.

## Method and sources

| Item | Value |
|---|---|
| Package source | Official PyPI only — `https://pypi.org/pypi/<name>/<version>/json` |
| Integrity source | PyPI Integrity API (PEP 740) — `https://pypi.org/integrity/<name>/<version>/<file>/provenance` |
| Advisory sources | OSV API `ecosystem=PyPI` at the pinned version; GitHub Advisory Database `ecosystem=pip` |
| Verification date | 2026-07-22 |
| Target platform | Windows, CPython 3.14.2, AMD64, tag `cp314` — confirmed from the project interpreter |
| Supported range | Windows CPython 3.11+, per the project's `requires-python = ">=3.11"` |

Hashes below were **read from PyPI metadata, not computed from downloaded files**, because S1 prohibits downloading. See Limitations.

## 1. Closure conformance to ADR-0008

The eight packages and pins below match the ADR-0008 approved closure exactly. Nothing was added, removed, or re-pinned. No package is yanked.

| Package | Pin | requires_python | License (PyPI metadata) |
|---|---|---|---|
| `jsonschema` | `==4.26.0` | `>=3.10` | MIT (`license_expression`) |
| `attrs` | `==26.1.0` | `>=3.9` | MIT (`license_expression`) |
| `jsonschema-specifications` | `==2025.9.1` | `>=3.9` | MIT (`license_expression`) |
| `referencing` | `==0.37.0` | `>=3.10` | MIT (`license_expression`) |
| `rpds-py` | `==2026.6.3` | `>=3.11` | MIT (`license_expression`) |
| `typing-extensions` | `==4.16.0` | `>=3.9` | **PSF-2.0** (`license_expression`) |
| `rfc3339-validator` | `==0.1.4` | `>=2.7, !=3.0.*..!=3.4.*` | MIT (legacy `license` field; no `license_expression`) |
| `six` | `==1.17.0` | `!=3.0.*,!=3.1.*,!=3.2.*,>=2.7` | MIT (legacy `license` field; no `license_expression`) |

**License position.** Seven MIT, one PSF-2.0. No copyleft anywhere in the closure. Two older packages carry the license only in the legacy free-text `license` field rather than a normalized `license_expression`; the value is unambiguous but is not machine-normalized.

**Binding Python constraint.** `rpds-py` at `>=3.11` is the strictest and matches the project's declared `requires-python = ">=3.11"`.

## 2. Transitive relations, as declared by PyPI metadata

Runtime dependencies only; extras are excluded.

| Package | Declares |
|---|---|
| `jsonschema` | `attrs>=22.2.0`, `jsonschema-specifications>=2023.03.6`, `referencing>=0.28.4`, `rpds-py>=0.25.0` |
| `referencing` | `attrs>=22.2.0`, `rpds-py>=0.7.0`, `typing-extensions>=4.4.0; python_version < "3.13"` |
| `jsonschema-specifications` | `referencing>=0.31.0` |
| `rfc3339-validator` | `six` |
| `attrs`, `rpds-py`, `typing-extensions`, `six` | none |

The closure is **complete and self-consistent**: every declared runtime dependency resolves inside the eight-package set. `typing-extensions` is conditional and is installed only on Python 3.11 and 3.12; it is absent on 3.13 and later, including the current 3.14.2 target.

`rfc3339-validator` is present because `jsonschema` registers its `date-time` format checker only when that import succeeds, under `suppress(ImportError)`. It is not reachable from the core `jsonschema` requirements.

## 3. Per-artifact SHA-256

### 3.1 Pure-Python packages — wheel and sdist

| Artifact | SHA-256 | Size | Uploaded |
|---|---|---|---|
| `jsonschema-4.26.0-py3-none-any.whl` | `d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce` | 90630 | 2026-01-07 |
| `jsonschema-4.26.0.tar.gz` | `0c26707e2efad8aa1bfc5b7ce170f3fccc2e4918ff85989ba9ffa9facb2be326` | 366583 | 2026-01-07 |
| `attrs-26.1.0-py3-none-any.whl` | `c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309` | 67548 | 2026-03-19 |
| `attrs-26.1.0.tar.gz` | `d03ceb89cb322a8fd706d4fb91940737b6642aa36998fe130a9bc96c985eff32` | 952055 | 2026-03-19 |
| `jsonschema_specifications-2025.9.1-py3-none-any.whl` | `98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe` | 18437 | 2025-09-08 |
| `jsonschema_specifications-2025.9.1.tar.gz` | `b540987f239e745613c7a9176f3edb72b832a4ac465cf02712288397832b5e8d` | 32855 | 2025-09-08 |
| `referencing-0.37.0-py3-none-any.whl` | `381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231` | 26766 | 2025-10-13 |
| `referencing-0.37.0.tar.gz` | `44aefc3142c5b842538163acb373e24cce6632bd54bdb01b21ad5863489f50d8` | 78036 | 2025-10-13 |
| `typing_extensions-4.16.0-py3-none-any.whl` | `481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8` | 45571 | 2026-07-02 |
| `typing_extensions-4.16.0.tar.gz` | `dc983d19a509c94dba722ee6abd33940f7c05a89e243c47e907eb4db6f1a43e5` | 113555 | 2026-07-02 |
| `rfc3339_validator-0.1.4-py2.py3-none-any.whl` | `24f6ec1eda14ef823da9e36ec7113124b39c04d50a4d3d3a3c2859577e7791fa` | 3490 | 2021-05-12 |
| `rfc3339_validator-0.1.4.tar.gz` | `138a2abdf93304ad60530167e51d2dfb9549521a836871b88d7f4695d0022f6b` | 5513 | 2021-05-12 |
| `six-1.17.0-py2.py3-none-any.whl` | `4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274` | 11050 | 2024-12-04 |
| `six-1.17.0.tar.gz` | `ff70335d468e7eb6ec65b95b99d3a2836546063f63acc5171de367e834932a81` | 34031 | 2024-12-04 |

### 3.2 `rpds-py==2026.6.3` — Windows wheels for CPython 3.11+

The release publishes **116 files**, of which **19 are Windows wheels**. All Windows wheels for the supported range are recorded below. Non-Windows wheels are out of scope for this wheelhouse.

| Artifact | SHA-256 | Size |
|---|---|---|
| `rpds_py-2026.6.3-cp311-cp311-win_amd64.whl` | `2c54a076ca4d370980ab57bc0e31df57bbe8d41340436a90ef8b1219a3cbb127` | 223219 |
| `rpds_py-2026.6.3-cp311-cp311-win32.whl` | `de3eceba0b683bcbb1ab93da016d0270df1f9ae7be716b40214c5dafac6ea45a` | 204453 |
| `rpds_py-2026.6.3-cp311-cp311-win_arm64.whl` | `168c733a7112e071bb7a66460e667edfcff06c017a3c523f7a8a8e08d0140804` | 219137 |
| `rpds_py-2026.6.3-cp312-cp312-win_amd64.whl` | `2c958bf94822e9290a40aaf2a822d4bc5c88099093e3948ad6c571eca9272e5f` | 220394 |
| `rpds_py-2026.6.3-cp312-cp312-win32.whl` | `501f9f04a588d6a09179368c57071301445191767c64e4b52a6aa9871f1ef5ed` | 202185 |
| `rpds_py-2026.6.3-cp312-cp312-win_arm64.whl` | `22bffe6042b9bcb0822bcd1955ec00e245daf17b4344e4ed8e9551b976b63e96` | 215753 |
| `rpds_py-2026.6.3-cp313-cp313-win_amd64.whl` | `9250a9a0a6fd4648b3f868da8d91a4c52b5811a62df58e753d50ae4454a36f80` | 219454 |
| `rpds_py-2026.6.3-cp313-cp313-win32.whl` | `8c3d1e9c15b9d51ca0391e13da1a25a0a4df3c58a37c9dc368e0736cf7f69df0` | 201710 |
| `rpds_py-2026.6.3-cp313-cp313-win_arm64.whl` | `900a67df3fd1660b035a4761c4ce73c382ea6b35f90f9863c36c6fd8bf8b09bb` | 215063 |
| **`rpds_py-2026.6.3-cp314-cp314-win_amd64.whl`** | **`0be972be84cfcaf46c8c6edf690ca0f154ac17babf1f6a955a51579b34ad2dc5`** | 220380 |
| `rpds_py-2026.6.3-cp314-cp314-win32.whl` | `882076c00c0a608b131187055ddc5ae29f2e7eaf870d6168980420d58528a5c8` | 202504 |
| `rpds_py-2026.6.3-cp314-cp314-win_arm64.whl` | `2a9c6f195058cb45335e8cc3802745c603d716eb96bc9625950c1aac71c0c703` | 215976 |
| `rpds_py-2026.6.3-cp314-cp314t-win_amd64.whl` | `c7b9a2f8f4d8e90af72571d3d495deebdd7e3c75451f5b41719aee166e940fc2` | 220600 |
| `rpds_py-2026.6.3-cp314-cp314t-win32.whl` | `6de4744d05bd1aa1be4ed7ea1189e3979196808008113bbbf899a460966b925e` | 201068 |
| `rpds_py-2026.6.3-cp315-cp315-win_amd64.whl` | `67e3a721ffc5d8d2210d3671872298c4a84e4b8035cfe42ffd7cde35d772b146` | 220430 |
| `rpds_py-2026.6.3-cp315-cp315-win32.whl` | `d483fe17f01ad64b7bf7cc38fcefff1ca9fb83f8c2b2542b68f97ffe0611b369` | 202864 |
| `rpds_py-2026.6.3-cp315-cp315-win_arm64.whl` | `6e84adbcf4bf841aed8116a8264b9f50b4cb3e7bd89b516122e616ac56ca269e` | 215877 |
| `rpds_py-2026.6.3-cp315-cp315t-win_amd64.whl` | `ae3d4fe8c0b9213624fdce7279d70e3b148b682ca20719ebd193a23ebfa47324` | 220719 |
| `rpds_py-2026.6.3-cp315-cp315t-win32.whl` | `913ca42ccad3f8cc6e292b587ae8ae49c8c823e5dce51a736252fc7c7cdfa577` | 201204 |
| `rpds_py-2026.6.3.tar.gz` (sdist) | `1cebd1337c242e4ec2293e541f712b2da849b29f48f0c293684b71c0632625d4` | 64051 |

**Wheel conclusion.** A Windows wheel exists for every CPython version in the supported range, on `win_amd64`, `win32`, and `win_arm64`, including free-threaded variants for 3.14 and 3.15. The current target, CPython 3.14.2 on AMD64, is served by `rpds_py-2026.6.3-cp314-cp314-win_amd64.whl`. **No local Rust or MSVC toolchain is required.**

### 3.3 Correction to ADR-0008 wording — `rpds-py` sdist

ADR-0008 states that the `rpds-py` release "publishes **no sdist**, so no local Rust or MSVC toolchain is ever invoked; conversely an unsupported platform fails outright rather than falling back to a source build."

**That statement is factually wrong.** `rpds_py-2026.6.3.tar.gz` exists on PyPI, hash recorded above. The error originated in the ADR-0008 drafting review and was not caught before acceptance.

Effect on the decision: **none, but the mitigation changes weight.** Because an sdist does exist, an unsupported platform *could* fall back to a source build and invoke a Rust toolchain. The control that prevents this is `--only-binary=:all:`, which is already mandatory under ADR-0008 Security and Execution Design rule 12 and REQ-11808. That control becomes **more** load-bearing, not less. No package needs to change and the wheel conclusion is unaffected.

**Resolved.** A narrow factual erratum to ADR-0008 was separately authorized and applied on 2026-07-22, recorded as revision `1.0.1-accepted`. The closure row now states that an sdist exists, that installing from source would require a Rust and MSVC toolchain, that `--only-binary=:all:` is a necessary fail-closed control against selecting it, and that a platform without a compatible wheel must fail rather than fall back to a source build.

The erratum changed nothing else: the ADR's `Accepted` status, its deciders, the eight-package closure, every pin, every license, the Product risk acceptance, the `[project.dependencies]` target, and every Security and Execution Design rule are unchanged, as is the Windows CPython 3.11+ wheel conclusion. **The erratum carries no authorization for S2 or any later stage.**

## 4. Advisory status at the pinned versions

Queried 2026-07-22.

| Package | Pin | OSV (`PyPI`) | GitHub Advisory (`pip`) |
|---|---|---|---|
| `jsonschema` | 4.26.0 | 0 | 0 |
| `attrs` | 26.1.0 | 0 | 0 |
| `jsonschema-specifications` | 2025.9.1 | 0 | 0 |
| `referencing` | 0.37.0 | 0 | 0 |
| `rpds-py` | 2026.6.3 | 0 | 0 |
| `typing-extensions` | 4.16.0 | 0 | 0 |
| **`rfc3339-validator`** | 0.1.4 | 0 | 0 |
| **`six`** | 1.17.0 | 0 | 0 |

**Query validity.** Both sources were exercised against control packages known to carry advisories: OSV returned 38 for `urllib3` and 16 for `requests`; GitHub Advisory returned 19 for `urllib3`. The zero results above are therefore real query results, not failed lookups.

### 4.1 What the zero results do and do not mean

**No advisory is currently recorded in those two databases, for those exact versions, as of 2026-07-22.**

This is **not** a statement of zero risk. It does not cover:

- advisories published after the query date;
- unreported, undisclosed, or embargoed issues;
- issues that exist but have never been assigned an advisory;
- Linux distribution package advisories, which track separately packaged versions and were deliberately not queried, because WAR Pro installs from PyPI on Windows and does not consume distribution packages.

### 4.2 Residual supply-chain risk that S1 does not eliminate

Recorded for `rfc3339-validator==0.1.4` and `six==1.17.0` specifically, per the S1 instruction.

| Risk | Detail | Status |
|---|---|---|
| No verifiable modern provenance | Both predate PyPI Trusted Publishing. The Integrity API returns **404** for both. Package authenticity cannot be verified the way it can for the other six. | **Accepted by Product** under R12 of ADR-0008, conditional on exact pins, hashes, single official source, `--only-binary=:all:`, and a pre-staged wheelhouse |
| Maintenance age | `rfc3339-validator` 0.1.4 was released 2021-05-12, five years before this review, with no later release. | Not eliminated |
| Legacy compatibility shim | `rfc3339-validator` depends on `six`, a Python 2 compatibility layer, which places a legacy package on the mandatory runtime path. | Not eliminated |
| Non-normalized license metadata | Both declare the license only in the legacy free-text field, with no `license_expression`. The value is unambiguous but not machine-normalized. | Not eliminated |
| Functional necessity | Neither can simply be dropped: without `rfc3339-validator`, `jsonschema` silently registers no `date-time` checker, defeating REQ-11804. | By design |

### 4.3 Authenticity of the pinned artifacts

| Package | PEP 740 provenance | Attested publisher repository |
|---|---|---|
| `jsonschema` | Present | `python-jsonschema/jsonschema` |
| `attrs` | Present | `python-attrs/attrs` |
| `jsonschema-specifications` | Present | `python-jsonschema/jsonschema-specifications` |
| `referencing` | Present | `python-jsonschema/referencing` |
| `rpds-py` | Present | `crate-py/rpds` |
| `typing-extensions` | Present | `python/typing_extensions` |
| `rfc3339-validator` | **Absent (404)** | — |
| `six` | **Absent (404)** | — |

Six of eight attest to recognised upstream repositories, which rules out a same-name lookalike for those. The remaining two rely on pinning plus hash verification alone.

## 5. Extras confirmation

**`jsonschema[format]` shall not be used.** It pulls in `rfc3987`, licensed `GNU GPLv3+`, which would introduce copyleft into a runtime that is otherwise MIT and PSF-2.0.

**`jsonschema[format-nongpl]` shall not be used.** It is license-safe but adds roughly nine packages covering `email`, `uri`, `duration`, `hostname`, colour and pointer formats. The Research Record contract declares exactly one `format` constraint, `date-time` on `created_at`, so the extra's dependency surface is disproportionate.

The closure therefore declares `rfc3339-validator` and `six` **directly**, which is the minimal way to make `date-time` enforceable. This matches ADR-0008 Security and Execution Design rule 5 and REQ-11805.

## 6. Designed wheelhouse procedure — DESIGN ONLY, NOT EXECUTED

The following was designed during S1. **It was not run.** No file was downloaded, no directory was created, and `.venv` was not modified. Execution belongs to S2 and requires separate authorization.

### 6.1 Requirements file

A hash-pinned requirements file, to be produced at S2 at a path S2 chooses. Every package is pinned with `==` and carries the SHA-256 of each artifact pip may legitimately select. `--require-hashes` refuses any unpinned or unhashed requirement, including transitive ones, which is why the closure must be complete.

```
# ET-026 runtime closure — Windows CPython 3.11+
# Source: official PyPI only. Hashes recorded 2026-07-22, see section 3.
jsonschema==4.26.0 --hash=sha256:d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce
attrs==26.1.0 --hash=sha256:c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309
jsonschema-specifications==2025.9.1 --hash=sha256:98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe
referencing==0.37.0 --hash=sha256:381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231
typing-extensions==4.16.0 --hash=sha256:481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8
rfc3339-validator==0.1.4 --hash=sha256:24f6ec1eda14ef823da9e36ec7113124b39c04d50a4d3d3a3c2859577e7791fa
six==1.17.0 --hash=sha256:4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274
rpds-py==2026.6.3 \
    --hash=sha256:0be972be84cfcaf46c8c6edf690ca0f154ac17babf1f6a955a51579b34ad2dc5 \
    --hash=sha256:9250a9a0a6fd4648b3f868da8d91a4c52b5811a62df58e753d50ae4454a36f80 \
    --hash=sha256:2c958bf94822e9290a40aaf2a822d4bc5c88099093e3948ad6c571eca9272e5f \
    --hash=sha256:2c54a076ca4d370980ab57bc0e31df57bbe8d41340436a90ef8b1219a3cbb127
```

`rpds-py` lists one hash per supported CPython minor on `win_amd64`; pip accepts an artifact whose hash matches any listed value. Supporting `win32` or `win_arm64` means adding those hashes from section 3.2. `typing-extensions` is listed because it is required on 3.11 and 3.12; on 3.13 and later pip will not select it.

### 6.2 Build the wheelhouse

Run on the target platform, with network access, once.

```
pip download ^
    --only-binary=:all: ^
    --require-hashes ^
    --index-url https://pypi.org/simple ^
    --dest wheelhouse ^
    -r requirements-et026.txt
```

`--only-binary=:all:` is mandatory: it prevents any source distribution from being selected and therefore prevents build-time code execution. This matters specifically because `rpds-py` **does** publish an sdist, contrary to the ADR-0008 wording corrected in section 3.3.

### 6.3 Verify the wheelhouse

Recompute the hash of every downloaded file and compare it to section 3. This is the step that upgrades the record from "hashes as reported by PyPI" to "hashes of the bytes actually obtained".

```
Get-ChildItem wheelhouse -File | ForEach-Object {
    "{0}  {1}" -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name
}
```

Any mismatch, or any file not present in section 3, aborts S2.

### 6.4 Offline install

```
pip install ^
    --no-index ^
    --find-links wheelhouse ^
    --require-hashes ^
    -r requirements-et026.txt
```

`--no-index` guarantees no network resolution occurs at install time.

### 6.5 Post-install verification

- `pip list` must show exactly the closure plus the pre-existing test tooling. Any additional package aborts S2.
- The wheelhouse is **platform- and interpreter-bound**. A wheelhouse built for `cp314` / `win_amd64` does not serve `cp311` or `win_arm64`. Additional targets require either building on those targets or using `pip download --platform --python-version --abi --only-binary=:all:`.

## 7. Limitations and items not yet verified

| # | Item | Resolution point |
|---|---|---|
| 1 | Hashes were **read from PyPI metadata**, not computed from downloaded bytes, because S1 prohibits downloading. | S2 section 6.3 |
| 2 | The wheelhouse procedure is **designed and unexecuted**. Its behaviour on the target machine is unproven. | S2 |
| 3 | The advisory result is a snapshot dated 2026-07-22 and must be re-run immediately before installation. | S2 |
| 4 | Only Windows artifacts were enumerated for `rpds-py`. The other 97 files of the release were not recorded. | Out of scope |
| 5 | Linux distribution advisories were not queried. | Out of scope for a PyPI-on-Windows deployment |
| 6 | The upstream source code of the eight packages was **not** read or audited. This review covers metadata, licensing, advisory status, provenance, and artifact integrity, not code behaviour. | Not planned |
| 7 | ~~The ADR-0008 sdist statement is wrong and remains uncorrected.~~ **Resolved 2026-07-22** — a separately authorized narrow factual erratum was applied to ADR-0008, revision `1.0.1-accepted`. No closure, version, license, or risk acceptance changed. | Closed |
| 8 | Whether pip's resolver picks exactly this closure on a 3.11 or 3.12 interpreter was not exercised. | S2 |

## 8. S1 acceptance against the ET-026 criteria

| ET-026 S1 acceptance item | Result |
|---|---|
| Closure matches ADR-0008 exactly | **PASS** — eight packages, eight pins, nothing added, removed, or re-pinned |
| Hashes captured | **PASS with limitation** — captured from official PyPI metadata; byte-level confirmation deferred to S2 per limitation 1 |
| OSV and GitHub Advisory re-checked at the pinned versions, result recorded without describing an empty result as zero risk | **PASS** — section 4, with control-group validation and an explicit non-zero-risk statement |
| `rpds-py` Windows wheel for the target interpreter confirmed to exist | **PASS** — `cp314-cp314-win_amd64`, hash recorded; full 3.11+ matrix also confirmed |
| Prohibited actions avoided | **PASS** — no package added, removed, or re-pinned; no extras used; no lockfile policy decided; no CI created; nothing downloaded or installed |

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial S1 record. Verification only; nothing executed, downloaded, or installed. |
| 1.0.1 | 2026-07-22 | Recorded that the ADR-0008 `rpds-py` sdist statement was corrected by a separately authorized narrow erratum, ADR-0008 revision `1.0.1-accepted`. No verification result, hash, closure, license, or risk position changed. S2 through S8 remain unauthorized. |
