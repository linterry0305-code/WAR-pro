# IR-121 — Organization-Independent Review of ET-074

## Formal Checksum Generation for the ET-073 Fresh v0.3.0 Release Candidate

| Field | Value |
|---|---|
| Status | **Approved with Observation — organization-independent** |
| Date | 2026-08-10 |
| Review type | **Organization-independent.** New session, no participation in ET-074's authoring, Work Order, hash recomputation, evidence production, or IR-120. Matches this Repository's established two-tier pattern (IR-096→IR-097, IR-098→IR-099, IR-116→IR-117, IR-118→IR-119). |
| Object under review | ET-074 Work Order, ET-074 Execution Record, IR-120, `evidence/et-074/*`, the staging-side manifest copy, the ET-073 frozen artifact at `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\` |
| Supporting evidence treated as input, not authority | ET-073 (Work Order, Execution Record, `evidence/et-073/*`), IR-118, IR-119, ET-070 (Work Order, Execution Record, `evidence/et-070/*`, structural precedent), RR-002, ADR-0012 |

## 1. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did you author ET-074? | No |
| 2 | Did you author its Work Order? | No |
| 3 | Did you calculate any ET-074 checksum? | No — this review computed its own fresh checksums independently from raw bytes; it did not participate in ET-074's own computation |
| 4 | Did you create any ET-074 evidence file? | No |
| 5 | Did you create or copy `WAR-Pro-v0.3.0-SHA256SUMS.txt`? | No |
| 6 | Did you author IR-120? | No |
| 7 | Did you participate in deciding ET-074's checksum methodology? | No |
| 8 | Did you participate in ET-073 build execution? | No |
| 9 | Do you have transcript continuity with ET-074's execution session? | No |
| 10 | Do you already know ET-074's conclusions from agent memory rather than Repository evidence? | No — this session's memory holds no prior record of ET-074, IR-120, or this repository; every fact below was independently re-derived this session from raw Repository/staging state |

**Gate result: passed. No Stop Condition triggered.**

## 2. Repository Baseline (freshly re-derived, this session)

```
git rev-parse --abbrev-ref HEAD                         → main
git rev-parse HEAD                                       → 63ca74f654d587df7244b0497b15c200b2f6363f
git log -1 --format='%H%n%P%n%s'                         → subject: "build(et-074): formal SHA-256 checksum generation for ET-073 fresh v0.3.0 RC"
                                                             parent: 93a3d0b0b37d8d6ac7dd7786d918ad5a57814726
git rev-list --left-right --count origin/main...HEAD      → 0 behind / 78 ahead
git tag -l                                                → v0.1.0, v0.2.0 (no v0.3.0)
git ls-remote --tags origin                               → v0.1.0 (37c9f8f6/434cf37c), v0.2.0 (5963d814/e8e906ec) only
git diff --stat / --cached --stat                         → both empty
git diff --check                                          → clean, exit 0
```

The Mission prompt's candidate commit (`63ca74f654d587df7244b0497b15c200b2f6363f`) is confirmed correct by this independent re-derivation, not accepted on the prompt's authority. Working tree carries only the pre-existing, unrelated `?? wheelhouse/`. No unexplained tracked drift, no unexpected post-ET-074 commit, no unexpected `v0.3.0` tag or GitHub Release, no publication-state drift. **No Stop Condition.**

## 3. ET-074 Commit Verification

```
git cat-file -p HEAD           → single parent line (93a3d0b0...); no second parent
git show --name-status HEAD    → 8 added paths, no modification, no deletion
git diff-tree -r HEAD~1 HEAD   → all modes 000000 → 100644 (pure additions)
```

Exactly 8 changed paths, all `A` (added), all mode `100644`, no binary:

- `evidence/et-074/{WAR-Pro-v0.3.0-SHA256SUMS.txt, checksum-provenance.json, fresh-validation-evidence.txt, provisional-vs-formal-comparison.txt, sha256.json}` (5)
- `tasks/{ET-074-formal-checksum-generation-execution-record.md, ET-074-formal-checksum-generation-work-order.md, IR-120-et-074-formal-checksum-generation-session-level-review.md}` (3)

No production code, no `.spec`, no test file, no Catalog, no Matrix, no historical evidence edit. **Matches Work Order §11 exactly.**

## 4. ET-073 Artifact Authority

IR-119 §26 (independently re-read): "ET-073: Approved with Observation — organization-independent," raising no unresolved Defect. §24 names "a future Checksum Generation and Publication Preparation ET (not started, not authorized, out of scope)" as the next eligible step. **Condition for ET-073's eligibility as this checksum work's input is independently confirmed satisfied**, not merely asserted by ET-074's own text.

## 5. Frozen Byte Gate (independently recomputed, this session, three tool implementations)

```
sha256sum "<staging>\WAR-Pro-v0.3.0-windows-x64.zip"        → 76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a
sha256sum "<staging>\dist\WAR Pro\WAR Pro.exe"               → d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f

powershell Get-FileHash -Algorithm SHA256 (ZIP)              → 76624B2C18FD4BBE50044528715178C449C50E7FD3D4C8C735EDCD3F84249D0A
powershell Get-FileHash -Algorithm SHA256 (EXE)               → D2B82DF810C574CDDBD35FF371BBABDA955286E69E37C5014B5984CD6243E77F

python (3.10.6, deliberately a different interpreter than the
.venv 3.14.2 used at build time) hashlib.sha256, chunked read  (ZIP)  → 76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a
python hashlib.sha256, chunked read (EXE)                     → d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f
```

All three independently implemented computations agree with each other and with the formal values recorded in `evidence/et-074/checksum-provenance.json` and `WAR-Pro-v0.3.0-SHA256SUMS.txt`. File sizes independently confirmed: ZIP 11,847,372 bytes, EXE 2,300,273 bytes — matching `handoff-manifest.json` exactly. **No mismatch. No Blocking Finding.**

## 6. ZIP-internal EXE Verification (independently re-derived, this session)

```python
z = zipfile.ZipFile(zip_path)
z.testzip()                        → None
len(z.namelist())                  → 949
z.namelist()[0]                    → "WAR Pro/WAR Pro.exe"
data = z.read("WAR Pro/WAR Pro.exe")
hashlib.sha256(data).hexdigest()   → d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f
staged_exe_bytes == data           → True
```

**The EXE bytes inside the ZIP are byte-identical to the frozen staged onedir EXE.** Independently confirmed, not accepted from ET-074's own text. No Blocking Finding.

## 7. Formal Manifest Audit

```
wc -c evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt   → 175
wc -l                                                  → 2
xxd (head/tail)                                        → no BOM (starts 0x37 '7'); LF only (0x0a, no 0x0d); trailing newline present
```

Exactly two lines, `sha256sum`-compatible format, 64-char lowercase hex digest, two-space separator, bare filenames (`WAR-Pro-v0.3.0-windows-x64.zip`, `WAR Pro.exe`) — no path, no extra file, no accidental ET-070 (`6d0c6626...`/`50a96488...`) hash values present. Deterministically parseable. **Matches Work Order §7 exactly. No defect.**

## 8. Manifest Copy Consistency

```
diff evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt "<staging>\WAR-Pro-v0.3.0-SHA256SUMS.txt"
→ exit 0, no output
```

Both copies: 175 bytes, byte-identical. **No encoding/newline divergence. No finding.**

## 9. Provenance Binding

`evidence/et-074/checksum-provenance.json`, independently read in full: binds the formal checksum to `source_build_et` (ET-073), `source_build_commit` (`151d482e...`), `et_073_commit` (`cece814...`), `organization_independent_review_of_source` (IR-119), `staging_path` (the exact `v0.3.0-et073` root, distinct from ET-069's `v0.3.0` root), artifact size, and formal hash — not filename alone. `sha256.json` independently re-checked: covers `checksum-provenance.json`, `provisional-vs-formal-comparison.txt`, `WAR-Pro-v0.3.0-SHA256SUMS.txt`, `fresh-validation-evidence.txt`; all four hashes independently recomputed this session (`sha256sum evidence/et-074/*.json evidence/et-074/*.txt`) and matched exactly. **Provenance is sufficient to exclude misattribution to the ET-069 artifact, which shares the same canonical filenames at a different staging path.**

## 10. ET-070 Historical Separation

```
evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt   → 6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba (ZIP)
                                                    50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313 (EXE)
```

Distinct from ET-074's values (`76624b2c...`/`d2b82df8...`) at every character. ET-070's `checksum-provenance.json` records `staging_path` `...\v0.3.0\` (no `-et073` suffix) and `source_build_commit` `3f5513ee...` (ET-069's HEAD) — unmodified. `git log --oneline -- evidence/et-070/` shows this review's own working tree carries no change under that path. **ET-074 is a fresh checksum chain, not a textual refresh of ET-070. ET-070's own bytes remain bound to ET-069, untouched.**

## 11. Freeze Preservation

```
sha256sum (re-run after all of this review's own read activity, including the ZIP-internal
extraction in §6 and the full evidence-file re-hash in §9)
→ ZIP  76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a  (unchanged)
→ EXE  d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f  (unchanged)
```

Identical to §5. **No ZIP rewrite, no repack, no byte mutation occurred as a result of ET-074's or this review's own activity. No Blocking Finding.**

## 12. K-1 Assessment (independently re-classified, not inherited from IR-120)

IR-120's K-1: the formal values are numerically identical to ET-073's provisional values (expected — the artifact is unmutated), and a reader skimming only the manifest, without `provisional-vs-formal-comparison.txt`, could mistake this for an uncritical copy. Independently re-verified this session (§5–§6): the evidence set discloses three genuinely independent tool implementations (GNU coreutils, .NET/PowerShell, Python stdlib) rather than one restated value, and this review's own from-scratch recomputation (a fourth independent pass, using a different Python interpreter than any prior session used) reproduces the identical result. **Reclassified: Observation, non-blocking. Adequately disclosed. Does not affect artifact authority or hash correctness.**

## 13. K-2 Assessment (independently re-classified)

IR-120's K-2: ET-074's evidence now supersedes ET-070's evidence as the current engineering basis for REQ-12214, and this supersession is not reconciled into the Requirements Catalog or Traceability Matrix text. Independently confirmed: `git diff --name-only -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` against ET-074's commit is empty — ET-074 correctly did not touch either file. Governance reconciliation is explicitly a future, separate GOV-tier act (RR-002 §5, GOV-021 sequence), not something an engineering-tier checksum ET is authorized to perform. **Reclassified: Informational, non-blocking. Correct scope discipline, not a gap requiring remediation from this ET.**

## 14. RB-4 Boundary

`tasks/RR-002-v0.3.0-release-readiness-review.md` §5 (independently re-read this session): "RB-4 | SHA-256 checksum of the release binary | **Standing** (GOV-021: engineering evidence exists, but REQ-12214's `published` condition is unmet...)." ET-074 produces exactly that engineering evidence — freshly and formally — for the current (ET-073) artifact. **ET-074 satisfies engineering checksum generation. It does not satisfy publication. RB-4 remains Standing**, and ET-074 makes no claim to the contrary anywhere in its Work Order (§13), Execution Record, or evidence set.

## 15. REQ-12214 Boundary

Independently re-read `tasks/RR-002-...md` §5: RB-10's sole remaining constituent is REQ-12214, itself unmet ("`published`" text). ET-074 restores fresh, artifact-current engineering evidence for REQ-12214's engineering half but does not, and could not by its own scope, mutate `spec/04-requirements-catalog.md` or the Traceability Matrix (§3, §13 confirm no such path touched). **`release-unverified` (i.e., REQ-12214 unimplemented/unpublished) remains the correct current governance tier. ET-074 is not, and does not claim to be, a Catalog mutation.**

## 16. RB-10 Preservation

No commit path under `spec/` or `tasks/RR-*`/`tasks/GOV-*` exists in ET-074's diff (§3). RB-10's constituent set (REQ-12214 only, per the GOV-016→GOV-021 sequence) is unaffected — no discharge, no narrowing, no claim to the contrary found anywhere in the eight files. **No Major Finding.**

## 17. RB-12 Preservation

`evidence/et-074/checksum-provenance.json` §`no_rb_req_change` and the Work Order §13/§16 explicitly disclaim any RB-12 discharge. Independently confirmed: no EXE launch, no dialog test, no fault injection, no smoke revalidation performed anywhere in ET-074's evidence chain or in this review's own activity (§11's re-hash is read-only). **RB-12 remains Standing / further advanced only, per IR-119 §21 — unaffected.**

## 18. Runtime / Build Boundary

Searched ET-074's eight files and this session's own activity for build/launch evidence: none found. No PyInstaller invocation, no rebuild, no artifact regeneration, no production/test source modification anywhere in ET-074's changed-file set (§3). **Checksum-only ET, confirmed.**

## 19. Checksum Methodology Audit

`checksum-provenance.json`'s `hash_computation_method` names GNU coreutils `sha256sum`, PowerShell `Get-FileHash` (.NET implementation), and Python 3.10 `zipfile`+`hashlib` as three distinct tool implementations, each independently re-run in this review (§5–§6) with an independently different Python interpreter than any of ET-074's own recorded invocations. **These are genuine independent recomputations against raw bytes, not three commands reading one manifest — confirmed by this review's own from-scratch execution, not merely inspection of ET-074's text.**

## 20. Manifest Consumer Suitability

Criteria: unique provenance (§9 — bound by ET ID, staging path, source commit, size, hash, not filename alone), correct hashes (§5–§6), frozen bytes (§11), historical separation (§10), no filename ambiguity given path-based selection (§9, consistent with `handoff-manifest.json`'s own `next_et_verification_procedure`). **A future ET-075 or release-governance cycle can unambiguously use this manifest to prove ET-073's artifact integrity, provided it follows provenance-based (not filename-based) selection — a condition already satisfied by the existing evidence design, not newly imposed by this review.**

## 21. State Preservation

§3's exact 8-file commit diff contains no path under `spec/`, `adr/`, `tasks/RCR-*`, any pre-existing `tasks/*.md`, `evidence/et-070/**`, or `evidence/et-073/**`. No covert governance mutation found. **Confirmed.**

## 22. IR-120 Assessment

IR-120, independently read in full: discloses at its own header, in bold, that it is same-session and explicitly not organization-independent, and states it cannot fulfil that requirement. Its K-1/K-2 findings are honestly disclosed, non-overclaiming, and this review's own independent re-derivation (§12–§13) confirms them in substance while re-classifying severity independently rather than inheriting IR-120's labels verbatim. No false publication claim, no RB discharge claim, no overclaim found anywhere in IR-120. **IR-120 is an honest, correctly-scoped self-review.**

## 23. Fresh Validation (independently re-run, this session)

```
.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider   → 565 passed, 7 skipped, 2 warnings in 2.84s
.venv/Scripts/python.exe -m pip check                        → No broken requirements found.
git diff --check                                             → clean, exit 0
git tag -l                                                    → v0.1.0, v0.2.0 (unchanged)
```

Identical to the figures in `evidence/et-074/fresh-validation-evidence.txt`. Independent ZIP/EXE SHA-256 (§5), file-size checks (§5), ZIP-internal EXE comparison (§6), manifest parse (§7), manifest-copy byte comparison (§8), provenance binding (§9), staging freeze recheck (§11): all independently performed and confirmed above. No binary tracked unexpectedly (§3). No tag, no push, no GitHub Release found anywhere in Repository state.

## 24. Ranked Findings

| ID | Severity | Category | Blocking | Summary |
|---|---|---|---|---|
| O-1 (was K-1) | Observation | Evidence clarity | No | Formal hashes are numerically identical to ET-073's provisional hashes (expected, artifact unmutated). Independently re-confirmed via a fourth, from-scratch recomputation this session (§5–§6) that the equality reflects genuine independent re-derivation, not a copy. |
| O-2 (was K-2) | Informational | Governance traceability | No | ET-074's evidence supersedes ET-070's as the current REQ-12214 engineering basis; reconciliation into the Catalog/Matrix is correctly left to a future, separate GOV-tier act — confirmed as correct scope discipline, not a gap (§13). |

Artifact authority, hash correctness, independent recalculation quality, manifest correctness, provenance uniqueness, staging/repo manifest consistency, ET-070 historical separation, and freeze preservation are each independently confirmed correct (§4–§11). No Defect, no Major Nonconformance, and no Blocking Finding was found in any of the twenty-three audit items above.

## 25. Final Decision

```
ET-074: Approved with Observation — organization-independent.
```

| # | Question | Answer |
|---|---|---|
| 1 | Is ET-074's checksum correct? | Yes — independently reproduced by four distinct computations across this review and ET-074's own session (§5). |
| 2 | Is the ZIP hash correct? | Yes (§5). |
| 3 | Is the EXE hash correct? | Yes (§5–§6, both onedir and ZIP-internal copies). |
| 4 | Is the manifest correct and machine-parseable? | Yes (§7). |
| 5 | Is evidence uniquely bound to ET-073, not ET-069? | Yes (§9–§10). |
| 6 | Is the artifact still frozen? | Yes (§11). |
| 7 | Is ET-070 correctly preserved as historical? | Yes (§10). |
| 8 | Are K-1/K-2 blocking? | No — both reclassified Observation/Informational (§12–§13, §24). |
| 9 | Does ET-074 require remediation? | No. |
| 10 | Can ET-074 serve as formal integrity evidence for future RB-12 packaged verification and release-governance work? | Yes, as engineering-tier checksum evidence only — not as RB-4/RB-9/RB-10/RB-12 discharge or publication authorization. |

**Approval does not constitute**: RB-4 discharge, REQ-12214 publication, RB-10 discharge, RB-12 discharge, Release Gate approval, or publication authorization. None of these was claimed by ET-074, IR-120, or this review.

## 26. Remediation Determination

None required. O-1 and O-2 are disclosed, non-blocking observations already correctly handled by the existing evidence design; no Acceptance Criterion was violated.

## 27. Formal ET-074 Status

ET-074: **Complete — organization-independently reviewed (this document), Approved with Observation.** Supplies fresh, artifact-current formal SHA-256 checksum evidence for the ET-073 v0.3.0 release candidate. Does not discharge RB-4, RB-9, RB-10, or RB-12. Does not publish, tag, or release anything.

## 28. Explicit Non-Actions (this review)

| Non-action | Confirmed |
|---|---|
| ET-074 modified | No |
| IR-120 modified | No |
| Checksum manifest modified | No |
| ET-073 artifact modified | No |
| Catalog / Matrix modified | No |
| RR-002 or any RB/Requirement state changed | No |
| Rebuild performed | No |
| EXE launched | No |
| RB-12 packaged verification performed | No |
| Publication, push, tag, or GitHub Release performed | No |

## Traceability

IR-121 (this review — organization-independent, new-session); ET-074 (Work Order, Execution Record, both objects under review, unmodified); IR-120 (session-level self-review, object under review, unmodified, its findings independently reconfirmed and reclassified, not merely repeated); ET-073/IR-118/IR-119 (source artifact and its own organization-independent review, unmodified); ET-070/IR-098/IR-099 (historical structural precedent, unmodified, bound to superseded ET-069 bytes); RR-002 (RB-4/RB-9/RB-10/RB-11/RB-12 current state, read, not edited); a future ET-075 or release-governance cycle (may consume this manifest per §20's provenance-based selection condition, not started here); a future RB-12 packaged-verification ET (**not started, not authorized, out of scope**); publication/push/tag/GitHub Release (**not started, not authorized, out of scope**).
