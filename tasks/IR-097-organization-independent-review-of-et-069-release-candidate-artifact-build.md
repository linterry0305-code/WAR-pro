# IR-097 — Organization-Independent Review of ET-069

## Release Candidate Artifact Build

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-07 |
| Review type | Organization-Independent Review of ET-069 |
| Object under review | ET-069 Work Order, ET-069 Execution Record, `evidence/et-069/*`, IR-096, the staged artifact at `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0\`, commit `c11668dbf76a9709c7119d428d1f9e65a5daa301` |
| Same session as ET-069's own authoring | **No** |
| Reviewing agent | Fresh session; no transcript continuity with the session that authored ET-069, ran its build, or wrote IR-096; no participation in ET-069's build, ZIP construction, artifact freeze, provisional hash generation, handoff preparation, or smoke validation; no participation in the Scope Derivation that designed ET-069; no prior knowledge of ET-069's conclusions from Agent memory (memory store independently searched for `wuzhi-invest-skill`/`ET-069`/`IR-096`/`WAR Pro`/`REQ-12214` — no match) |

## 1. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did this review's author write ET-069 (Work Order or Execution Record)? | No |
| 2 | Did this review's author write the ET-069 Execution Record? | No |
| 3 | Did this review's author participate in ET-069's build, ZIP construction, artifact freeze, provisional hash generation, handoff preparation, or smoke validation? | No |
| 4 | Did this review's author write IR-096? | No |
| 5 | Does this review's author have transcript continuity with the ET-069 authoring/execution session? | No — separate session, unrelated prior context (an Obsidian/EMS knowledge-base project); no chat summary, agent memory, or Completion Report relied upon as fact |
| 6 | Did this review's author participate in the Scope Derivation that designed ET-069? | No |
| 7 | Does this review's author already know ET-069's conclusions from Agent memory rather than Repository evidence? | No — memory store independently searched, no match found |

**Gate passed. All answers are No. Proceeding.**

## 2. Repository Baseline (independently re-derived)

| Check | Observed |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `c11668dbf76a9709c7119d428d1f9e65a5daa301` |
| HEAD subject | `feat(et-069): build and freeze v0.3.0 Release Candidate artifact` |
| HEAD parent | `3f5513ee172ea64b590c741c43d845508a9717f6` (`docs(ir-095): independently review ET-068 release artifact strategy`) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 54 ahead / 0 behind |
| `git status --short` | `?? wheelhouse/` only |
| `git diff --stat` / `git diff --cached --stat` | both empty |
| `git diff --check` | clean, exit 0 |
| Tags | `v0.1.0`, `v0.2.0` — no `v0.3.0` tag |

No divergence from ET-069's own disclosed baseline. Re-checked a second time immediately before authoring this document (after all technical verification below): HEAD and `git status --short` unchanged. No Stop Condition triggered.

## 3. ET-069 Commit Object Verification

`git cat-file -p c11668d` and `git diff-tree --no-commit-id --name-status -r c11668d`, independently run:

| Field | Value |
|---|---|
| Tree | `04cea3e9f83a4619d51985639fa79253d0ba38b6` |
| Parent | `3f5513ee172ea64b590c741c43d845508a9717f6` — single parent, linear, no merge |
| Author/Committer | `linterry0305-code <linterry0305@gmail.com>`, identical timestamp |
| Files changed | Exactly 11, all `A` (Added): 8 files under `evidence/et-069/`, 3 files under `tasks/` (`ET-069-*-work-order.md`, `ET-069-*-execution-record.md`, `IR-096-*.md`) |
| File modes | All `100644` (regular text file); no executable bit, no binary |
| Subsequent commits after `c11668d` | None — `c11668d` is `HEAD` |

**Verdict: matches ET-069's own disclosed commit boundary (Work Order §13, Execution Record §15) exactly. No undisclosed file.**

## 4. Primary-Source Reconstruction

Independently re-read in full: ET-069 Work Order, ET-069 Execution Record, IR-096, ET-068 Work Order, ET-068 Execution Record, IR-095, ADR-0012, RCR-007, IR-058 §23, GOV-020 Execution Record, IR-093, `desktop_app.spec`, ET-062 Work Order (Phase A/B), ET-063 Work Order (Phase A), `spec/governance/release-readiness-checklist.md` Sections F–H, current `spec/04-requirements-catalog.md` (REQ-12214 row and full Revision History table), current `spec/governance/traceability-matrix.md` GOV-008 section. Every citation checked against ET-069's own claims was found accurate on direct read — no fabricated, mischaracterized, or stale citation found. `git log -1 --format=%H -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` independently resolves to `fdd7486` (the GOV-020 commit) — confirming neither the Catalog nor the Matrix was touched by ET-068, IR-095, or ET-069, exactly as each of those documents itself discloses.

## 5. Work Order Integrity

ET-069's Work Order fully authorizes exactly what the Execution Record claims to have done: one PyInstaller `--onedir` build, one ZIP-freeze, provisional-hash computation, staging handoff, and a two-part smoke test (§1, §5–§12) — no checksum publication, no RB/REQ status change (§16, §18). An explicit, itemized Authorized File Boundary (§13, eleven files) and Stop Conditions (§15) are present. Completion-language restrictions and a commit-boundary rule (§17) are present and were followed exactly (§3 above).

**One inherited, non-blocking structural limitation, not unique to ET-069**: because the Work Order, Execution Record, and IR-096 were all committed together in a single commit (rather than the Work Order being committed separately before the build began), a reader cannot independently verify from git history alone that the committed Work Order blob is byte-identical to what existed immediately before the build started — there is no earlier commit containing only the Work Order to diff against. This is the identical, already-disclosed structural property IR-058 O-1/O-2 identified for this Repository's governance-commit convention generally (**"a structural property of this Repository's governance model," "not a [specific ET's] defect"**), re-confirmed here to apply equally to ET-069. Not escalated — see Finding F-5.

## 6. Source and Toolchain Binding — independently re-derived, not accepted from the Execution Record

| Item | ET-069's claim | Independently verified |
|---|---|---|
| Python version | `3.14.2` | `.venv\Scripts\python.exe -V` → `Python 3.14.2`. Match. |
| PyInstaller version | `6.21.0` | `pip show pyinstaller` → `6.21.0`. Match. |
| `desktop_app.spec` SHA-256 | `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc` | Independently recomputed from the file on disk: **identical match.** |
| HEAD used for build | `3f5513ee172ea64b590c741c43d845508a9717f6` | Confirmed as ET-069's commit parent (§3) and as IR-095's own commit — the correct, most-recent commit at the time ET-069 was authored. |
| `wheelhouse/` not used as build input | Claimed untouched, pre-existing, unrelated | Independently inspected: contains 12 `.whl` files, all belonging to the pre-existing 8-package runtime closure (`jsonschema`, `attrs`, `rpds_py`, etc.) — none referenced by `desktop_app.spec`'s `datas`/`binaries` lists (spec re-read in full, §4 above). Not a PyInstaller input. |
| `desktop_app.spec` unmodified | Claimed unmodified | Confirmed via the independent hash match above, and via `git log -1 -- desktop_app.spec` predating this span. |

**No discrepancy found.**

## 7. Staging Artifact Existence and Integrity

Directly inspected `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0\` (not inferred from the manifest):

- `WAR-Pro-v0.3.0-windows-x64.zip` — present, 11,847,110 bytes.
- `dist\WAR Pro\WAR Pro.exe` — present, 2,299,778 bytes.
- `dist\WAR Pro\_internal\config\` — present, all four required YAML files (`decision_weights.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`, `source_trust.yaml`).
- `handoff-manifest.json` — present.
- `build\` PyInstaller workpath cache — absent, as the Work Order §11/Execution Record §5 disclose it was deleted after a successful build.
- Path confirmed **not** a symlink or junction (`os.path.islink` → `False`).

**Artifact exists exactly as claimed. No file was modified by this review.**

## 8. Independent Hash Recalculation

Recomputed directly from the actual bytes on disk (not read from any evidence file):

| Artifact | Independently recomputed SHA-256 | ET-069's recorded value | Match |
|---|---|---|---|
| `WAR-Pro-v0.3.0-windows-x64.zip` (staging) | `6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba` | same | **Yes** |
| `WAR Pro.exe` (staging onedir copy) | `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313` | same | **Yes** |
| `WAR Pro/WAR Pro.exe` (extracted from inside the ZIP, via Python `zipfile.read`) | `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313` | same (claimed byte-identical to onedir copy) | **Yes — ZIP-internal EXE, staging onedir EXE, and the recorded provisional hash are all identical** |

`zipfile.ZipFile.testzip()` independently re-run: `None` (no bad entry). 949 entries, first entry `WAR Pro/WAR Pro.exe` — both independently confirmed.

**These remain PROVISIONAL ENGINEERING IDENTITY HASHES, not a published REQ-12214 checksum — see §14 below. This review's independent recomputation confirms artifact identity/mutation-detection integrity only.**

## 9. Manifest Identity Verification

`diff` between `evidence/et-069/handoff-manifest.json` (repository copy) and `<staging>\v0.3.0\handoff-manifest.json` (staging copy): **exit 0, no output — byte-identical.** Independently confirmed via SHA-256 of both files: identical (`ae99a6bd1603679fa526acffc93fccc63c21d6eba699c6c6bb1ef5bddb5a8714`). Manifest content independently read in full: contains every field the Work Order §10 requires — logical name, exact filename, absolute staging path, source commit SHA and tree identity, spec hash, Python/PyInstaller versions, build command, ZIP-construction summary, freeze timestamp, both artifacts' sizes and provisional hashes, ZIP entry count, a six-step next-ET verification procedure, and explicit `no_rebuild_rule`/`no_overwrite_rule`/`no_publication_status` fields.

## 10. ZIP Structure and Inventory Verification

Directly read the ZIP's own central directory (not the inventory text file) and cross-checked every one of its 949 entries, programmatically, against `evidence/et-069/zip-inventory.txt`:

| Check | Result |
|---|---|
| Entry count | 949 (ZIP) = 949 (inventory) = 949 (onedir file count, independently recounted by `os.walk`) |
| Per-entry CRC32/compressed-size/uncompressed-size/arcname vs. committed inventory | **0 mismatches across all 949 entries** |
| Duplicate entries | 0 |
| Directory-traversal (`..`) entries | None found |
| Absolute-path entries | None found |
| Top-level directory | Exactly one: `WAR Pro/` |
| Path separators | Forward slash only (no backslash in any arcname) |
| Four required config YAMLs present at `WAR Pro/_internal/config/` | All four present, exact paths |
| Onedir total bytes (independently summed) | 26,712,464 — matches Execution Record §5 exactly |

**No inventory defect, no missing/extra entry, no path or size inconsistency found.**

## 11. ZIP Construction Evidence Assessment

The one-time construction script itself no longer exists (confirmed absent from the scratchpad path, consistent with the Work Order §8's mandated single-use, delete-after-use discipline). Its claimed behavior — `ZIP_DEFLATED`/compresslevel 6, sorted `os.walk` ordering, single top-level `WAR Pro/` directory, forward-slash arcnames, abort-on-existing-output, post-build `testzip()`/`namelist()` integrity check — is **externally verifiable from the ZIP's own bytes**, independently confirmed in §10 above (sorted, deterministic top-level structure; integrity check reproduced and passing). The script's deletion does not impair auditability of the *result* it produced, though it does mean the *exact procedure* is provable only by its effects on the ZIP, not by re-reading the script itself — this is the same disclosed trade-off the Work Order §8 itself states ("matching the user's standing rule for one-time scripts").

## 12. Freeze-Point Assessment

The Freeze Point (Build Output, per ET-068 §4.7 and ET-069 Work Order §9) is disclosed as: PyInstaller build → ZIP construction → integrity check pass, in that order, with no write after. This review cannot independently re-observe the *sequence* of events from 2026-08-05 (no timestamped filesystem journal was inspected), but it independently confirms the **outcome the freeze rule requires**: the ZIP's and both EXE copies' bytes, recomputed fresh in this review (§8), are byte-identical to the values recorded at freeze time, and no subsequent commit or file-modification touched `evidence/et-069/*` after `c11668d` (§2–§3). This is consistent with "no mutation since freeze," which is what the freeze rule is meant to guarantee for a future consumer.

## 13. Smoke-Test Assessment

Independently re-read `evidence/et-069/smoke-test-evidence.txt`: Part 1 (recipe-level pytest, own fresh build) — 2 passed; Part 2 (artifact-level, against ET-069's own staged exe) — real PID `17080`, PID-matched window, `WM_CLOSE`, exit code `0`, no lingering window; Part 3 — no residual process. The distinction between Part 1 (corroboration, different binary) and Part 2 (the actual required evidence, this artifact's own binary) is correctly disclosed and not conflated anywhere in the record.

**Fresh, independent artifact-level re-verification performed by this review** (a new launch, not a re-citation): the staged `dist\WAR Pro\WAR Pro.exe` was launched directly by this review's own script (deleted after use), using the identical PID-matched-window technique:

```
subprocess pid=23248 (a new, distinct PID from ET-069's own 17080 — confirms this is a fresh launch, not a re-read of old evidence)
window handle found: hwnd=199268
WM_CLOSE sent
process exited on its own with exit_code=0
window still present after exit: False
RESULT=PASS
```

No-residual-process re-check (`Get-Process -Name "WAR Pro"`): no matching process. Staged EXE re-hashed immediately after this review's own launch: **unchanged** (`50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313`), confirming this review's own smoke test did not mutate the frozen artifact.

## 14. Artifact Handoff Executability

Walked the manifest's own 10-point-equivalent checklist independently, as a future Checksum Generation ET reviewer would:

| # | Item | Result |
|---|---|---|
| 1 | Locate exact staging path | Found directly, unambiguous |
| 2 | Confirm canonical ZIP exists | Confirmed (§7) |
| 3 | Recompute hash | Done, matches (§8) |
| 4 | Compare against manifest | Done, matches exactly (§9) |
| 5 | Confirm source commit/toolchain | Done, matches (§6) |
| 6 | Confirm no rebuild needed | Artifact already exists, verified, no rebuild required |
| 7 | Fail closed on mismatch | Manifest's own step 4 explicitly states any mismatch is a Stop Condition, not a rebuild trigger |
| 8 | Cross-session persistence | Confirmed — this review, a new session two days later, found the staging path fully intact and unmutated |
| 9 | No undocumented manual steps | The six-step `next_et_verification_procedure` is self-contained and was independently followed end-to-end without needing any outside knowledge |
| 10 | Mutation/deletion risk of the staging path | **Not eliminated** — see Finding F-6 below |

**Handoff mechanism is genuinely executable, independently exercised end-to-end in this review, and sufficient for a future Checksum Generation ET to consume without a new governance decision.**

## 15. Provisional Hash Disclosure Assessment

Independently re-read `build-provenance.json`, `handoff-manifest.json`, and the Execution Record §7/§13: the "provisional, non-published, non-REQ-12214, non-RB-discharging" disclosure appears verbatim and in bold in all three, exactly as IR-096 K-1 describes. Independently searched `evidence/et-069/*` and both ET-069 task files for `"REQ-12214 implemented"`, `"checksum published"`, `"RB-4 discharged"`, `"RB-9 discharged"`, `"RB-10 discharged"`, `"release-ready"` — no such claim found asserted as fact anywhere. IR-096 K-1's own framing (highest-risk item, adequately disclosed, not itself a defect) is independently reassessed as accurate.

## 16. Architecture/Requirements/Governance Assessment

Independently confirmed (§4, §2): no ADR created or modified since `fdd7486`; no Requirement text changed; `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` byte-unmodified since GOV-020 (`fdd7486`); REQ-12214 still recorded not implemented; RB-4, RB-9, RB-10 all still recorded Standing (RB-10 narrowed to REQ-12214 only, by GOV-020, unchanged since); "**Release blocking: Yes**" and "v0.3.0 remains not release-ready" both retained verbatim in the current committed Catalog text. No security/SBOM overclaim, no publication authorization, no tag, no hidden release-policy change found anywhere in the ET-068→ET-069 span.

## 17. Fresh Validation (independently executed this review, not quoted from ET-069's or IR-096's own record)

```
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```
**557 passed, 7 skipped, 2 warnings** — identical to ET-069 Execution Record §10, IR-096 §10, GOV-020 §12, and IR-093 §10's own freshly-executed figures. The two warnings are the pre-existing, unrelated `jsonschema.RefResolver` deprecation notice.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0.

Additionally, independently re-run this review: changed-file boundary verification across the full `fdd7486..HEAD` span (§4, §6) — empty for every prohibited path; no-binary-tracked verification — all `evidence/et-069/*` files confirmed text/JSON by direct type inspection; full independent hash recomputation (§8); full manifest comparison (§9); full ZIP integrity/inventory verification (§10); fresh artifact-level smoke test (§13); no-residual-process verification (§13); no-tag verification (§2); no-push verification (§2, still 0 behind / 54 ahead, one commit more than ET-069's own 53-ahead figure, exactly as expected since ET-069's own commit is now included).

## 18. Findings

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| **F-1** | Informational | Evidence match | No | Every material claim in ET-069's Work Order, Execution Record, and evidence set was independently re-derived from primary sources and raw bytes this review, and found accurate with zero discrepancies: repository baseline, commit boundary, toolchain binding, staging artifact existence, both provisional hashes (ZIP, EXE, and ZIP-internal EXE), full 949-entry ZIP inventory, manifest byte-identity, and the full governance chain (ADR-0012, RCR-007, IR-058, ET-068, IR-095, GOV-020, IR-093, current Catalog/Matrix state). |
| **F-2** | Informational | Fresh verification | No | This review's own independent, freshly-launched artifact-level smoke test (a new subprocess, PID `23248`, distinct from ET-069's own PID `17080`) reproduces PASS — clean `WM_CLOSE` exit at code `0`, no residual process — confirming the staged binary's behavior is not a one-time fluke and that no mutation occurred between ET-069's freeze and this review (EXE hash unchanged before/after this review's own launch). |
| **F-3** | Low, disclosed (carried forward from IR-096 K-1) | Evidence-clarity | No | The provisional SHA-256 values remain the single highest-risk item for a future reader to misread as a published checksum; disclosure is prominent (bold, in three files) and independently reassessed adequate. A future Checksum Generation ET must re-state this disclosure itself, not silently inherit it. |
| **F-4** | Informational, disclosed (carried forward from IR-096 K-2) | Process-boundary | No | Smoke-test Part 1 (recipe-level pytest) exercises a different, freshly-built binary than Part 2's actual staged artifact; correctly disclosed and never conflated with artifact-level evidence anywhere in the record. |
| **F-5** | Observation, non-blocking | Structural, repo-wide, disclosed | No | ET-069's Work Order, Execution Record, and IR-096 were committed together in one commit, so no earlier commit exists containing only the Work Order to independently verify it was unchanged since before the build began. This is the identical, already-disclosed structural property of this Repository's own governance-commit convention that IR-058 O-1/O-2 first identified generally — not new, not unique to ET-069, not itself a defect. |
| **F-6** | Observation, non-blocking | Operational risk | No | The external staging directory anchoring the entire artifact-handoff mechanism (`wuzhi-invest-release-staging\v0.3.0\`) is an ordinary user-owned folder with no automated backup, access control, or integrity monitoring beyond manual re-hashing. This review found it fully intact two days after freeze, but nothing in ET-068's or ET-069's own text establishes a durability guarantee beyond "fixed, named, persistent, not subject to automatic OS cleanup." A future Checksum Generation ET's own Work Order should re-verify existence and hash-match before treating the artifact as still valid (which the manifest's own six-step procedure already requires it to do) rather than assume persistence. |

No Minor Nonconformance, no Major Nonconformance, no Defect, and no Blocking Finding identified anywhere in ET-069's Work Order, Execution Record, evidence set, or the staged artifact itself.

## 19. Final Decision

```
IR-097 Decision: Approved with Observation
```

**Basis.** Every substantive, independently-checkable claim in ET-069's Work Order and Execution Record — the Repository Reconstruction Gate, the ET-068/IR-095 authority derivation, toolchain and spec-hash binding, real staging-artifact existence, both provisional identity hashes (recomputed from raw bytes, not read from evidence files), the full 949-entry ZIP inventory (cross-checked entry-by-entry against the ZIP's own central directory), the handoff-manifest byte-identity across its two copies, both smoke-test parts (plus a fresh, independently-launched third confirmation by this review), the regression/`pip check`/`git diff --check` figures, and the Release-Readiness Boundary (REQ-12214 still not implemented; RB-4/RB-9/RB-10 still Standing; v0.3.0 still not release-ready) — was independently re-derived in this separate session, with no reliance on ET-069's, IR-096's, or any prior document's own conclusions, and found accurate. The findings above (F-3 through F-6) are disclosed, non-blocking Observations, consistent with this Repository's own established practice of surfacing rather than hiding residual risk.

## 20. Remediation Determination

**No remediation required of ET-069, its evidence, or the staged artifact.** F-5 and F-6 are directed at future governance/engineering discipline (a future ET's own Work Order re-verifying staging persistence; this Repository's own already-accepted single-commit governance convention), not at ET-069 itself.

## 21. Future Checksum Generation ET Eligibility

**ET-069 and its staged artifact are approved as a valid input to the future Checksum Generation and Publication Preparation ET (ET-068 §4.21b).** That future ET must still independently perform its own six-step verification (per `handoff-manifest.json`'s own `next_et_verification_procedure`) rather than skip it on the strength of this review — this review's approval establishes that the artifact and its handoff mechanism are sound *as of 2026-08-07*, not a standing exemption from that future ET's own re-verification obligation.

## 22. What This Review Does Not Prove

Does not prove v0.3.0 is release-ready — it is not, and no document in this Repository claims it is. Does not implement, compute, or publish a REQ-12214 checksum. Does not discharge RB-4, RB-9, or RB-10. Does not perform a security/malware scan of the compiled binary's own bytes (no such obligation is defined anywhere in this Repository — see GOV-020 §5/§6 Decision 1's own finding). Does not verify PyInstaller build determinism or byte-for-byte reproducibility across different machines or toolchain versions (ET-068 §4.8 itself disclaims this). Does not guarantee the staging artifact will remain unmutated between this review and whenever a future Checksum Generation ET actually runs — that ET must re-verify per the manifest's own procedure, not rely on this review's snapshot. Does not start, scope, or authorize any Checksum Generation and Publication Preparation ET, tag, push, or GitHub Release action.

## Traceability

IR-097 (this review — organization-independent); ET-069 (Work Order, Execution Record, both objects under review, unmodified by this review), commit `c11668dbf76a9709c7119d428d1f9e65a5daa301`; IR-096 (session-level, unmodified, self-disclosed as not organization-independent — this review supplies that missing tier); ET-068 (unmodified) §4.21(a); IR-095 (organization-independent, Approved with Observation, unmodified) Findings F-3/F-4 (closed by ET-069, independently reconfirmed closed by this review, §14); ADR-0012 (Accepted, unmodified) D4/D5/D12; RCR-007 (Approved, unmodified) REQ-12214; IR-058 §23 (RB-4/RB-9/RB-10 original definitions, unmodified) — also O-1/O-2, the precedent for Finding F-5; GOV-020 (unmodified) — RB-10 narrowing, RB-4/RB-9 standing, last commit to touch Catalog/Matrix (`fdd7486`); IR-093 (unmodified); the staged artifact at `wuzhi-invest-release-staging\v0.3.0\` (inspected, hash-verified, re-launched read-only by this review, not modified); a future Checksum Generation and Publication Preparation ET (ET-068 §4.21b) — explicitly not started, not scoped, not authorized by this review, its own eligibility to consume ET-069 as input affirmed in §21; REQ-12214 (explicitly not implemented, not started by this review); RB-4/RB-9/RB-10 (explicitly not discharged by this review).
