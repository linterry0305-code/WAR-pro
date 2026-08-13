# IR-152 Organization-Independent Review of ET-095

| Field | Value |
|---|---|
| Document ID | IR-152 |
| Date | 2026-08-13 |
| Reviewed | ET-095 Work Order and Execution Record; ET-094 Work Order, Execution Record, and raw evidence; current repository/Git baseline |
| Decision | **Approved with Observation** |
| Publication | Not authorized |

## 1. Independence and fresh baseline

The review was performed against the repository state independently reconstructed from Git and the preserved ET-094 evidence. No product code, tests, dependencies, packaging configuration, historical evidence, remote state, or release metadata was changed.

| Check | Fresh result |
|---|---|
| Root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `bebfbf08e18903550848469ce3cf711a933586cb` |
| Parent | `068ed029e787c18828d5045d4402fe3bbe6781b8` |
| Subject | `docs(et-095): reconcile stopped et-094 release boundary` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Relation | `124 ahead / 0 behind` for `HEAD...origin/main` |
| Tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` |
| Worktrees | One |
| Tracked diff | None |
| `git diff --check` | Clean |
| `.git/index.lock` | Absent; no active Git process observed |

The worktree contains pre-existing untracked ET-091/ET-092/ET-094 evidence, task records, IR-147, and `wheelhouse/`. They were preserved and excluded from the ET-095 commit-scope assessment.

## 2. ET-095 commit integrity

Commit `bebfbf08e18903550848469ce3cf711a933586cb` has the recorded subject and parent and adds exactly the ET-095 Work Order and Execution Record. It contains no product, test, dependency, packaging, release, tag, remote, or publication change. The commit diff passes `git diff --check`.

The Execution Record's statement that the ET-095 files were currently untracked is stale relative to this review baseline: the files are now tracked by the specified commit. This is a temporal snapshot observation, not a substantive authorization defect.

## 3. ET-094 disposition and artifact

ET-094 is correctly disposed as **Stopped**, not Completed, Aborted, Failed, or release-ready. Its own stop conditions were met: a release-impacting security finding was present and packaged clean-exit smoke was not established.

The preserved ZIP `evidence/et-094/artifacts/WAR-Pro-v0.3.0-windows-x64.zip` was independently hashed as:

`DA85DA0A88931DF1F634E9C32B2CABAD0C97E8BEE97AA803BABA94EF4DEEA46D`

The ZIP contains `WAR Pro.exe` and the four required configuration YAML files. It remains historical/diagnostic/stopped-cycle evidence only; it is not a final candidate or release artifact.

## 4. Security and runtime finding

The raw evidence identifies Grype `0.112.0`, offline scan mode, valid database schema `v6.1.9`, built `2026-07-23T07:03:49Z`, and scan exit success. It records `CVE-2026-7210` as High with NVD CVSS 3.1 score `7.5`, matched to embedded Python `3.14.2` at `_internal/python314.dll`, with fixed version `3.14.6`.

This is a true runtime-version finding, not a demonstrated false positive. Application-specific exploitability is not independently established, but the release-impacting finding is sufficient to preserve the stop under the stated policy. A supported fixed runtime, initially Python 3.14.6 or a later supported security release, must be qualified before a new release decision.

The current local environment still reports Python `3.14.2`, PyInstaller `6.21.0`, and pytest `9.1.1`; no remediation was performed by this review.

## 5. Smoke and environment classification

`pip check` passed. The governed packaged smoke did not pass: pytest failed while creating `C:\Users\林豐穎\AppData\Local\Temp\et094-pytest` with `PermissionError: [WinError 5]`, before product assertions or the smoke fixture ran. This is a Context A pytest temporary-directory/cache environment failure, not a product assertion result and not Context B qualification. The direct probe's lack of a clean titled-window exit also leaves the packaged clean-exit criterion unproven.

The Git write issue is likewise an environment/evidence-commit gap. The current state shows no stale `.git/index.lock`; no lock repair, ACL change, bypass, reset, clean, or other workaround is authorized. Untracked ET-094 evidence remains preserved rather than retroactively rehabilitated.

## 6. Governance boundary and successor

Release Notes, Release Declaration, E3, RR-005, RB disposition changes, REQ-12214 promotion, tagging, pushing, GitHub Release, publication, published checksum, and release authorization remain out of scope and unchanged. `REQ-12214` remains release-unverified and the standing RB controls remain standing.

ET-096 is eligible as the next bounded work order: **Python Runtime Security Remediation / Toolchain Qualification**. It must capture runtime provenance, dependency/PyInstaller compatibility, native Context B regression, packaged clean-exit smoke, fresh artifact identity and SHA-256, and a fresh security scan. A changed runtime/toolchain requires a new candidate identity and fresh qualification; C3/ET-094 evidence cannot qualify the changed candidate.

## 7. Findings and final decision

1. **Observation:** ET-095's embedded baseline and commit-status statements are historical snapshots and must not be read as the current baseline.
2. **Release blocker:** ET-094's embedded Python 3.14.2 has a High CVE-2026-7210 finding with a reported fix at 3.14.6.
3. **Qualification gap:** packaged clean exit remains unproven; the pytest `WinError 5` is environmental and occurred before product assertions.
4. **Evidence gap:** ET-094 evidence is still untracked in the current worktree, while ET-095 itself is committed; no retroactive completion or publication follows.
5. **Sequencing:** ET-096, followed by independent review and a fresh C4-or-successor qualification cycle, is required before any release documentation or authorization.

**Final decision: Approved with Observation.** ET-095's substantive reconciliation is accepted. ET-094 remains Stopped and not release-ready. No release authorization is granted.

## Traceability

ET-095; ET-094; ET-093; IR-151; IR-150; IR-149; C3 `0c289b79b2c4b140a0f3b1321e909e997ba5a99e`; RB-4; RB-9; RB-10; RB-11; REQ-12214; RR-004.
