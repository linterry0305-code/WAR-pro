# IR-120 — Review of ET-074

## Formal Checksum Generation for the ET-073 Fresh v0.3.0 Release Candidate (Session-Level Review)

| Field | Value |
|---|---|
| Status | **Approved — session-level review only** |
| Date | 2026-08-10 |
| Review type | **Session-level review. This review is same-session with ET-074's own authoring, hash recomputation, and evidence production, and is explicitly NOT organization-independent.** |
| Object under review | ET-074 Work Order, ET-074 Execution Record, `evidence/et-074/*`, the staging-side manifest copy |
| Supporting evidence treated as input, not authority | ET-073 (Work Order, Execution Record), IR-118, IR-119, ET-070 (Work Order, Execution Record — structural precedent), IR-098, IR-099, `tasks/RR-002-v0.3.0-release-readiness-review.md` |

## 0. Independence Disclosure — read this first

| Question | Answer |
|---|---|
| Was this review produced by the same session and agent instance that performed the Repository Reconstruction Gate, recomputed the SHA-256 values, generated the Checksum Manifest, and wrote the Execution Record? | **Yes.** |
| Is this an organization-independent review? | **No.** |
| Does this review claim to fulfil ET-074's eventual organization-independent-review requirement? | **No. It explicitly does not, and cannot.** |
| Does this review have authority to close ET-074 at an organization-independent tier, or to edit the Requirements Catalog / Traceability Matrix, or to discharge RB-4/RB-9/RB-10/RB-11/RB-12? | **No.** |
| Is a further, future organization-independent review (a different session, no participation in this ET's authoring/execution) recommended? | **Yes**, matching this Repository's own established two-tier pattern (IR-096→IR-097, IR-098→IR-099, IR-116→IR-117, IR-118→IR-119) for every prior implementation-type ET. |

This is a same-session self-review: a structured, adversarial pass by the author over its own work, useful for catching mechanical errors and for making the work legible to a genuine independent reviewer, and worth nothing as independence evidence in its own right.

## 1. Work Order Authority — re-checked, not accepted at face value

Independently re-read IR-119 §26 in full: "ET-073: Approved with Observation — organization-independent," with §24's traceability line naming "a future Checksum Generation and Publication Preparation ET (not started, not authorized, out of scope)" as the next eligible step. No unresolved Defect against ET-073 was found anywhere in IR-119. **Verdict: authority for ET-074's exact, narrower scope is derivable from IR-119's own explicit eligibility statement plus ET-068 §4.21(b)'s original scope definition (as ET-070 itself relied on) — not invented, not merely asserted by the Work Order's own text.** The Mission prompt supplied no inline hash values and explicitly instructed fresh, independent re-derivation from repository/staging state rather than acceptance of its own text — independently re-confirmed followed throughout ET-074's Work Order and Execution Record (neither document cites the Mission prompt as a source of any hash, commit SHA, or size value).

## 2. Scope Boundary — re-checked

`git status --short` at this review's own point of execution shows exactly `evidence/et-074/` and the two `tasks/ET-074-*.md` files, all untracked/pre-commit, plus the pre-existing `wheelhouse/`. This file (IR-120) is the next and last Authorized File. No further untracked repository path exists. **No scope creep found.**

## 3. Prohibited File Compliance — re-checked

`git diff --name-only -- desktop_app desktop_app.spec war_pro pyproject.toml adr "tasks/RCR-*" spec/04-requirements-catalog.md spec/governance/traceability-matrix.md config schemas tests wheelhouse evidence/et-070 evidence/et-073` independently re-run: **empty.** No pre-existing `tasks/*.md` or `evidence/et-0NN/*` (other than `et-074/`) shows as modified. **No Prohibited File was touched.**

## 4. Frozen Artifact Preflight — re-checked, including the six-step handoff procedure

Independently re-walked `evidence/et-073/handoff-manifest.json`'s own `next_et_verification_procedure` a second time within this review: (1) staging path located; (2) ZIP/onedir EXE confirmed present, sizes matching; (3) SHA-256 re-verified a further time within this session (fresh `sha256sum` re-run against both files) — identical to Execution Record §6 values; (4) compared against the manifest's recorded provisional hashes — MATCH; (5) source-commit/toolchain binding re-confirmed (`desktop_app.spec` hash, `source_commit_sha` parent-chain) — unchanged; (6) no mismatch, so no Stop-and-fail-closed branch was exercised. **This is not a placeholder re-statement — the hash recomputation in this step used a fresh `sha256sum` invocation, independent of the specific invocation recorded in Execution Record §6, and produced an identical result**, giving this review its own additional independent confirmation of artifact identity within the same session, on top of the three already-independent methods (`sha256sum`, `Get-FileHash`, Python `zipfile`+`hashlib`) already used in the Work Order/Execution Record. **No defect found.**

## 5. Independent Re-Derivation Rule — re-checked, the highest-risk item

Independently re-read `evidence/et-074/provisional-vs-formal-comparison.txt` and `checksum-provenance.json`: both explicitly show the provisional value (cited from `evidence/et-073/handoff-manifest.json`) alongside multiple independently computed formal values and an explicit `MATCH` determination, rather than silently asserting correctness. As with ET-070's own K-1 finding (IR-098), the risk is that a future reader assumes the formal value was merely copied from ET-073 rather than independently rederived. This review finds the distinction adequately disclosed — §4 above performed a further independent recomputation this session, and the evidence set discloses three distinct tool implementations rather than one. **No defect found**, but flagged again as the item warranting a future organization-independent reviewer's own re-confirmation (§Findings below).

## 6. Checksum Manifest Correctness — re-checked

Independently re-opened both copies of `WAR-Pro-v0.3.0-SHA256SUMS.txt` (`evidence/et-074/` and the staging-side copy) and independently re-ran `diff`: byte-identical (exit 0). Independently re-verified: 175 bytes, no `\r` byte present, exactly two lines, two-space separator, bare filenames, trailing newline present. Independently re-parsed and re-verified each digest against Execution Record §6's values. No path, commit SHA, Python/PyInstaller version, or governance commentary found embedded in the manifest text. **Exactly matches Work Order §7's fixed format. No defect found.**

## 7. Binding Evidence — re-checked

Independently re-read `checksum-provenance.json` in full: contains artifact filenames/sizes, all formal SHA-256 values (including the ZIP-internal cross-check), the ET-073 source and commit SHAs, the IR-119 reference, the staging path, a hash-computation-method field naming all three tools used, the provisional-vs-formal comparison result, and explicit `no_artifact_mutation`/`no_rebuild`/`no_publication_status`/`no_rb_req_change` fields — satisfying Work Order §9 in full. Independently re-read `sha256.json`: covers all four other `evidence/et-074/` files, correctly excludes itself, mirrors the `evidence/et-070/sha256.json` precedent shape. Independently re-recomputed the SHA-256 of one evidence file (`WAR-Pro-v0.3.0-SHA256SUMS.txt`) and compared against `sha256.json`'s recorded value: `ef38f519a59f9c8ebb61e1ec979d39c480f0b688dfa5ea35e061759a9d7ebb8e` — **match**. **No defect found.**

## 8. Release Notes / Publication-Preparation Boundary — re-checked

Independently confirmed no `evidence/et-074/release-notes-draft.md` or any similarly named file exists, and `evidence/et-070/release-notes-draft.md` shows unmodified in `git status --short`. This is a deliberate scope narrowing, explicitly sourced to the governing Mission's own Release Notes Boundary instruction (Work Order §10), not an omission or an oversight. **No overclaim, no premature publication language, and no accidental scope gap found.**

## 9. Governance Gap Check

- The Execution Record correctly declines to edit the Requirements Catalog or Traceability Matrix, correctly disclosing that as out of scope for this engineering-tier ET, matching ET-070's own precedent.
- Independently searched: `git grep -n "REQ-12214 implemented\|REQ-12214 published\|RB-4 discharged\|RB-9 discharged\|RB-10 discharged\|RB-12 discharged\|release-ready" -- tasks/ET-074-*.md evidence/et-074/` returns no hit as an asserted, accomplished fact — all such phrases appear only in negated or disclaimed form (Work Order §13/§16, Execution Record §12's own explicit non-claims).
- No git tag, GitHub Release, push, or upload action found started, scoped, or implied anywhere in the new files. **No Governance Gap found.**

## 10. Fresh Validation — re-checked

Independently re-read `evidence/et-074/fresh-validation-evidence.txt`: **565 passed, 7 skipped, 2 warnings**; `pip check` clean; `git diff --check` clean, exit 0; prohibited-file diff empty; tags unchanged (`v0.1.0`, `v0.2.0`); ahead/behind `0`/`77`. Matches the Execution Record §13 figures exactly, and the pass-count increase from ET-070's 557 is independently explained (ET-071/ET-072 test additions), not an unexplained deviation. **No undisclosed discrepancy found.**

## Findings

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| K-1 | Low, disclosed | Evidence-clarity | No | The formal SHA-256 values are numerically identical to ET-073's provisional values (expected, since the artifact is unmutated). A future reader skimming only the Checksum Manifest, without also reading `provisional-vs-formal-comparison.txt`, could mistake this for an uncritical copy rather than an independent re-derivation. This review confirms the distinction is adequately disclosed in the evidence set (§5 above) and independently re-verified this session (§4), mirroring ET-070's own IR-098 K-1 finding. Flagged as the item a future organization-independent reviewer should re-confirm rather than silently inherit. |
| K-2 | Informational | Governance-traceability | No | This ET's checksum evidence now supersedes ET-070's evidence as the *current* engineering basis for REQ-12214, since ET-070's own evidence describes ET-069's now-superseded bytes. Neither ET-074 nor this review reconciles that supersession into the Requirements Catalog or Traceability Matrix text (correctly, per Work Order §13 — that is explicitly a future, separate governance-layer act). Flagged so a future GOV-tier record does not overlook that this reconciliation step remains open, distinct from RB-4/RB-9/RB-10's own discharge status (all still Standing). |

No Defect, no Condition, and no finding rises to blocking.

## Final Review Decision

```
ET-074: Approved — session-level only, NOT organization-independent.
```

**Basis.** Every substantive claim in ET-074's Work Order and Execution Record — the Repository Reconstruction Gate, the IR-119-derived authority basis, the Frozen Artifact Preflight (independently re-walked a further time in this review, with an additional fresh hash recomputation), the formal checksum generation and its provisional-vs-formal comparison across three independently implemented tools, the Checksum Manifest's exact format and byte-identical dual copies, the binding evidence, the deliberate Release Notes Boundary scope narrowing, the Requirement/Blocker non-overclaim, and the fresh validation figures — was independently re-derived in this same session by direct re-reading of the actual files, direct re-execution of hash computation and `git status`/`git diff`, and direct re-diffing of the two manifest copies. The two findings above (K-1, K-2) are disclosed, non-blocking observations, consistent with this Repository's own established practice. **A future organization-independent review (a different session, no participation in ET-074's authoring or execution) is recommended before this Checksum Manifest or its evidence is cited as satisfying ET-068 §4.18 item 1 (REQ-12214 engineering completion) at a governance tier**, matching this Repository's own two-tier precedent for every prior implementation-type ET.

## Explicit Non-Actions

| Non-action | Confirmed |
|---|---|
| Production code, `desktop_app.spec`, existing tests, ADR, RCR, Catalog, or Matrix modified | **No** |
| `evidence/et-070/**` or `evidence/et-073/**` modified | **No** |
| Requirements Catalog or Traceability Matrix entry changed | **No** |
| REQ-12214 declared implemented or published | **No** |
| RB-4, RB-9, RB-10, RB-11, or RB-12 declared discharged | **No** |
| v0.3.0 declared release-ready or released | **No** |
| Checksum Manifest published, uploaded, or posted anywhere | **No** |
| A Release Notes draft authored or rebound | **No** |
| A new PyInstaller build, re-zip, or artifact overwrite performed | **No** |
| Any runtime execution, smoke test, or fault injection of the EXE performed | **No** |
| Git tag, GitHub Release, or push performed | **No** |

## Traceability

IR-120 (this review — same-session, NOT organization-independent); ET-074 (Work Order, Execution Record, both treated as objects under review here, not yet committed at the time of this review's own authoring); trigger: IR-119 §24/§26; ET-073 (Approved with Observation — organization-independent per IR-119, unmodified); IR-118, IR-119 (unmodified, sealed); ET-070 (Closed, unmodified — structural precedent only, its own evidence describes different, superseded bytes); IR-098, IR-099 (unmodified, sealed); `spec/governance/traceability-matrix.md` (**unmodified**); the future organization-independent review of ET-074 (**recommended, not performed here**); REQ-12214 (explicitly not implemented or published, not started by this review); RB-4/RB-9/RB-10/RB-11/RB-12 (explicitly not discharged by this review).
