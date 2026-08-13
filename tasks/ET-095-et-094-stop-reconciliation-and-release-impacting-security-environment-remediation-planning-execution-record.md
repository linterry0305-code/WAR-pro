# ET-095 Execution Record

| Field | Value |
|---|---|
| Work Order | `tasks/ET-095-et-094-stop-reconciliation-and-release-impacting-security-environment-remediation-planning-work-order.md` |
| Date | 2026-08-13 |
| Mode | Read-only reconstruction and append-only planning |
| Final decision | **ET-094 Stopped; artifact historical/diagnostic/stopped-cycle; not release-ready** |
| OI status | Organization-independent review pending |

## 1. Repository baseline

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`
- Branch: `main`
- HEAD: `068ed029e787c18828d5045d4402fe3bbe6781b8`
- Parent: `724f171a20ab90d3fb66d10836022b4e43ac6d84`
- Subject: `docs(ir-151): corrective re-review of et-093 authorization`
- `origin/main`: `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`
- Relation: `123 behind / 0 ahead` for `HEAD...origin/main`
- Tags: `v0.1.0`, `v0.2.0`; no `v0.3.0`
- Worktrees: one
- `git status --short`: untracked `evidence/et-091/`, `evidence/et-092/`, `evidence/et-094/`, ET-091/ET-092/ET-094 task records, IR-147, and `wheelhouse/`; no tracked modification is shown.
- Staged diff: none. Unstaged tracked diff: none. `git diff --check`: clean.
- `.git/index.lock`: absent. Active Git process: none.
- Repository is on a local Desktop path, not a network/cloud path as observed from the path. Permissions visibility was not escalated; no lock creation test was performed because this is a read-only reconciliation.

## 2. ET-094 authorization and formal disposition

ET-094 was authorized by the ET-093 successor scope and IR-151's `Approved with Observation` decision for local build, fresh artifact, package/dependency validation, offline security evidence, local checksum, and documentation. Publication was explicitly out of scope.

The formal disposition is **Stopped**, not Completed, Aborted, Failed, or Incomplete. ET-094's own stop conditions were met: a release-impacting High security finding was present and clean packaged smoke exit was not established. The repository disposition is therefore **not release-ready**.

## 3. Preserved C3/build/artifact evidence

- C3 source: `0c289b79b2c4b140a0f3b1321e909e997ba5a99e`
- Build command: `.venv\\Scripts\\python.exe -m PyInstaller desktop_app.spec --noconfirm --clean --distpath "<staging>\\dist2" --workpath "<staging>\\build2"`
- Python: `3.14.2`; PyInstaller: `6.21.0`; Windows `10.0.26200`; PowerShell `5.1.26100.8875`
- PyInstaller exit: `0`
- Artifact: `evidence/et-094/artifacts/WAR-Pro-v0.3.0-windows-x64.zip`
- Size: `12,393,638` bytes
- SHA-256: `DA85DA0A88931DF1F634E9C32B2CABAD0C97E8BEE97AA803BABA94EF4DEEA46D`
- ZIP integrity and required executable/config entries: passed.
- `pip check`: passed, `No broken requirements found.`
- EXE signature: `NotSigned`; this remains a release disclosure requirement, not a security pass.

The hash was freshly re-read from the preserved ZIP and matches ET-094's recorded checksum. The artifact is **historical / diagnostic / stopped-cycle evidence only**. It must not be published, reused as a future fixed release artifact, called a final candidate, or called release-ready.

## 4. Security finding and external boundary

The raw scanner evidence is `evidence/et-094/grype-artifact.json`; scanner identity is Grype `0.112.0`, offline mode, with the preserved valid Grype DB schema `v6.1.9`, built `2026-07-23T07:03:49Z`, auto-update disabled. The raw file records 33 CVE matches, including multiple High findings; the ET-094 stop record specifically identified `CVE-2026-7210`.

For `CVE-2026-7210`:

- Severity: High in NVD / Grype; NVD CVSS 3.1 score `7.5`.
- Component: embedded CPython runtime, matched as Python `3.14.2`.
- Location: `_internal/python314.dll`.
- Fixed Python version reported by the scan: `3.14.6` (also fixed in 3.13.14 and later applicable branches).
- Finding identity and applicability: true positive at the runtime-version level; exploitability in this specific application is not independently assessed here.
- Suppression/ignore/acceptance: no existing policy evidence authorizes suppression, ignore, or accepted-risk treatment.

NVD states that the issue concerns insufficient Expat hash-flooding protection in `xml.parsers.expat` and `xml.etree.ElementTree`, and lists Python 3.14.0 through before 3.14.6 as affected. Python's official release page identifies 3.14.6 as the current sixth maintenance release of the 3.14 series. This makes runtime/toolchain remediation release-impacting; it is not a false-positive disposition.

## 5. Candidate and validation consequences

- C3 remains the source identity for the stopped ET-094 evidence.
- A Python runtime/toolchain change creates a new qualification boundary and must not be treated as the same validated candidate; use a fresh candidate identity (C4 or the successor identity authorized by the next work order).
- A fixed artifact requires a fresh rebuild, fresh artifact identity, fresh SHA-256, and fresh scan.
- Existing ET-092 Context B regression evidence remains valid only for its recorded C3/runtime context. It does not qualify the changed runtime/toolchain.
- A changed runtime/toolchain requires fresh full regression qualification, dependency compatibility review, PyInstaller compatibility validation, and native Context B validation.

## 6. Packaged smoke and pytest classification

The release checklist requires clean-environment/offline validation, and ET-094 did not establish packaged clean exit. The direct probe showed a responsive process but no titled top-level window or clean close within the timeout; cleanup terminated it. The governed packaged smoke test stopped during fixture setup before product assertions ran.

The exact failure was pytest temp initialization at `tmp_path_factory.mktemp("et063-onedir-build")`, attempting to create `C:\Users\\...\\AppData\\Local\\Temp\\et094-pytest`, with `PermissionError: [WinError 5]`. The same raw transcript records cache-path permission warnings. This is a Context A / pytest temporary-directory environment failure, not evidence of a product assertion failure and not Context B qualification. It must not be used to claim packaged smoke passed. A future fixed candidate needs a separately qualified packaged clean-exit smoke run in a known-good native Context B environment.

## 7. Git integrity and evidence commit gap

The current read-only checks show no stale `.git/index.lock` and no active Git process. The repository path is local Desktop. The current ET-094 evidence and task files are untracked, so ET-094 governance evidence remains uncommitted. This is a Git write-environment / evidence-commit gap, not evidence that ET-094 completed.

No workaround is authorized: do not copy the repository to bypass Git, bypass the index, fabricate commit objects, force locks, alter ACLs, change ownership, reset, or clean. If a future evidence commit is required and native Git remains unavailable, qualify a successor native Git write environment or obtain the required human action; do not repair the lock state inside this read-only task.

## 8. Release documentation and governance boundary

ET-094 did not issue release-ready Release Notes, Release Declaration, or E3. `RR-005`, `RB` disposition, `REQ-12214` promotion, tag, push, GitHub Release, publication, release authorization, and published checksum remain out of scope and unchanged. `REQ-12214` remains `implemented (engineering-complete), release-unverified`; RR-004 remains Not Ready; standing RB controls remain standing.

The ET-094 artifact, `wheelhouse/`, and all other user uncommitted evidence are preserved. No historical artifact is promoted retroactively.

## 9. Recommended next work order

**ET-096 — Python Runtime Security Remediation / Toolchain Qualification.** It should select a supported fixed runtime (initial target: Python 3.14.6 or a later supported security release), capture provenance, qualify dependencies and PyInstaller, run native Context B regression, perform packaged clean-exit smoke, produce a fresh artifact and SHA-256, and run a fresh scan. OI review must occur before any release-candidate or release-document decision.

## 10. Files changed and commit status

Added only:

- `tasks/ET-095-et-094-stop-reconciliation-and-release-impacting-security-environment-remediation-planning-work-order.md`
- `tasks/ET-095-et-094-stop-reconciliation-and-release-impacting-security-environment-remediation-planning-execution-record.md`

No product, test, dependency, packaging, existing evidence, release document, or remote state was changed. The ET-095 files are currently untracked and therefore **not committed**. A later commit must use native Git only and preserve the append-only evidence boundary.

## Final decision

**ET-094 remains Stopped and not release-ready.** The old ZIP is quarantined as historical/diagnostic/stopped-cycle evidence. Runtime remediation and a new qualification/build/scan/smoke cycle are required before any release decision. OI review is pending; there is no retroactive completion.
