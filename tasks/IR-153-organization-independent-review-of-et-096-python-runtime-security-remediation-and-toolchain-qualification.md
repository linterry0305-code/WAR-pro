# IR-153 Organization-Independent Review of ET-096

| Field | Result |
|---|---|
| Date | 2026-08-13 |
| Reviewed work order | `tasks/ET-096-python-runtime-security-remediation-and-toolchain-qualification-work-order.md` |
| Reviewed execution record | `tasks/ET-096-python-runtime-security-remediation-and-toolchain-qualification-execution-record.md` |
| Review type | Organization-independent reconstruction and evidence review |
| Decision | **Approved with Observation** |
| Qualification result | **ET-096 Stopped / not qualified** |
| Publication | Not authorized |
| Recommended successor | ET-097 Python 3.14.7+ security/toolchain compatibility resolution and native qualification |

## 1. Independence gate

The review is based on repository-resident work orders, execution records, prior
review records, raw scan files, prior regression outputs, build specification, and
the current Git state. No claim is made that this review is an independent native
Context B execution. The required separate Product Owner/non-Codex terminal run is
still absent, so the Context B gate is not passed.

## 2. Fresh repository reconstruction

| Item | Observed result |
|---|---|
| Root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `7da97b4` — `docs(ir-152): independently review et-095 reconciliation` |
| Tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` |
| Worktrees | One observed |
| Tracked worktree | Clean at review start; ET-091/092/094/096 evidence and task files are untracked |
| Git integrity | `git diff --check` clean; no release/push action observed |

The untracked evidence is preserved, but it is not yet a committed review trail.
This is a governance observation, not evidence of a product defect.

## 3. ET-096 disposition

The execution record's **Stopped / not qualified** disposition is correct. The
available evidence does not support Completed, Qualified, release candidate,
publication asset, or promotion to C4.

The following gates are supported:

- Python 3.14.2 was the historical embedded runtime.
- Python 3.14.6 was the intermediate target.
- Python 3.14.7 became the final evaluated isolated runtime.
- `pip check` and import sanity were recorded as PASS.
- PyInstaller 6.21.0 build exit was recorded as 0.
- `CVE-2026-7210` is absent from the 3.14.6 and 3.14.7 diagnostic scan records.

The following gates are not passed:

- ET-096 regression: `445 passed, 6 skipped, 2 warnings, 121 errors`, exit 1.
- The 121 errors are reported at pytest temporary-directory setup with
  `PermissionError: [WinError 5]`; this is not a product assertion result.
- Native non-admin Context B evidence was not produced.
- Packaged clean-exit smoke was not established.
- Two High findings remain on the 3.14.7 diagnostic runtime scan.

## 4. Runtime and dependency review

The record identifies an isolated `.et096\venv147` and a complete Python 3.14.7
Windows x64 runtime. It also records Python 3.14.7, pytest 9.1.1, PyInstaller
6.21.0, Tk 9.0, and `pip check` PASS. The existing `.venv` is stated to remain
unchanged. These claims are internally consistent with the work order's isolation
boundary, but the review treats them as execution-record claims because a complete
command transcript and independently replayable environment manifest are not
present under `evidence/et-096/`.

The formal regression baseline is independently supported by
`evidence/et-092/regression.stdout.txt`: `565 passed, 7 skipped, 2 warnings` with
exit code 0, repeated in the ET-091 evidence. That baseline belongs to the earlier
runtime/context and cannot qualify the changed 3.14.7 toolchain.

## 5. Security findings

| Finding | Evidence binding | Review disposition |
|---|---|---|
| CVE-2026-7210 | Embedded Python 3.14.2 in prior artifact; absent from both ET-096 scan records | Remediated at runtime-version level; no suppression observed |
| CVE-2026-15308 | `\\WAR Pro\\_internal\\python314.dll`, Python 3.14.7, High; fixed version reported as 3.15.0 | Remains release-impacting until reachability or remediation is formally qualified |
| CVE-2026-3087 | Same embedded Python 3.14.7 location, Windows-specific archive-path issue, High; no fixed version reported | Remains release-impacting until reachability or remediation is formally qualified |

The repository source search found no product-code use of `HTMLParser`,
`shutil.unpack_archive`, `zipfile`, `tarfile`, or `extractall` outside tests and
evidence. That is useful negative evidence, but it is not sufficient to clear the
High findings because frozen dependencies, future inputs, or indirect calls were
not exhaustively modeled. No suppression, allowlist, severity downgrade, or risk
acceptance is authorized by ET-096.

## 6. Raw evidence integrity observation

Both `evidence/et-096/grype-diagnostic.json` and
`evidence/et-096/grype-3.14.7-diagnostic.json` are present and contain the claimed
scan metadata and finding text. However, the current files fail PowerShell
`ConvertFrom-Json` with `Unrecognized escape sequence`, caused by unescaped
Windows backslashes in the serialized path fields. Therefore:

- the files are usable as preserved textual evidence;
- the files are not currently machine-replayable JSON evidence;
- the files must be regenerated or corrected in a separately authorized evidence
  repair, preserving scanner output, DB identity, timestamps, and checksums;
- this observation does not justify suppressing or downgrading either High finding.

## 7. PyInstaller and Tcl/Tk boundary

The recorded PyInstaller 6.21.0 build exit code 0 demonstrates build generation,
not runtime qualification. The recorded Tcl/Tk 9 `zipfs` warnings and missing
`tcl_library` / `tk_library` discovery, followed by failure to establish the
expected WAR Pro window and controlled clean exit, support a **high-confidence
packaging/toolchain compatibility issue**. The evidence does not establish a WAR
Pro application-logic defect. The distinction remains:

- product logic defect: not established;
- packaging/runtime compatibility defect: supported, pending controlled
  reproduction and upstream/configuration comparison;
- final release artifact: not established.

## 8. Context A / Context B classification

The pytest `tmp_path` / `WinError 5` failure is classified as an execution-context
or temporary-directory permission failure (Context A evidence), not as a Python
3.14.7 product regression. It also cannot be used as proof that Context B would
pass. A successor must run the full regression and packaged clean-exit smoke in a
native, non-admin Context B environment with explicit temp-root lifecycle evidence.

## 9. ET-097 scope decision

ET-097 is appropriately scoped if it remains a bounded successor with three linked
tracks:

1. resolve Python 3.14.7+ security applicability or select a supported patched
   runtime;
2. resolve PyInstaller/Tcl-Tk 9 packaging compatibility;
3. execute fresh native Context B regression and packaged clean-exit smoke.

The scope must not authorize release notes, declaration, E3, RR-005, tag, push,
publication, or release authorization before all fresh gates pass.

## 10. Candidate, artifact, and release boundary

C3 remains the historical source candidate for the stopped ET-094 cycle. ET-096's
runtime/toolchain change creates a new qualification boundary. The 3.14.7 ZIP and
onedir executable are diagnostic/toolchain qualification artifacts only; they are
not C4, a final release candidate, or a publication asset. ET-094's preserved ZIP
and checksum remain historical and must not be reused.

No release authorization, promotion, tag, push, or publication was observed.

## 11. Ranked findings

1. **P1 — Security qualification blocked:** CVE-2026-15308 and CVE-2026-3087
   remain High on the patched diagnostic runtime; no applicability decision or
   product mitigation has been formally accepted.
2. **P1 — Packaging qualification blocked:** controlled packaged clean exit was
   not established; Tcl/Tk 9 / zipfs compatibility remains unresolved.
3. **P1 — Regression qualification blocked:** 121 pytest setup errors and missing
   native Context B evidence prevent regression qualification.
4. **P2 — Evidence replayability:** both ET-096 Grype JSON files are invalid for
   standard JSON parsing because of unescaped Windows path separators.
5. **P2 — Evidence commit gap:** ET-096 evidence and records are untracked at the
   review point, so Git-integrity closure is not yet demonstrated.

## 12. Final decision

**Approved with Observation.** This approval applies only to the accuracy of the
ET-096 stopped/not-qualified disposition and the bounded successor recommendation.
It is not approval of a qualified runtime, release candidate, security pass, or
publication.

Recommended exact successor:

> **ET-097 — Python 3.14.7+ security/toolchain compatibility resolution and native
> qualification**

ET-097 should first repair or regenerate replayable scan evidence, determine
reachability/applicability for both remaining High findings, resolve the Tcl/Tk
packaging failure, then repeat full regression and packaged clean-exit smoke in a
separate native Context B environment. Only after those gates pass should a new
candidate identity or release-preparation work be considered.
