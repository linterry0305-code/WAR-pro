# IR-095 — Organization-Independent Review of ET-068

## v0.3.0 Release Artifact and Checksum Publication Strategy

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-05 |
| Review type | Organization-Independent Review of ET-068 |
| Object under review | ET-068 Work Order, ET-068 Execution Record, IR-094, commit `061be140772f97cc939826745fd82445841ee022` |
| Same session as ET-068's own authoring | **No** |
| Reviewing agent | Fresh session/instance; no transcript continuity with the session that authored ET-068 or IR-094; did not participate in REQ-12214/RCR-007 scope derivation |

## 1. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did this review's author write ET-068 (Work Order or Execution Record)? | No |
| 2 | Did this review's author write the ET-068 Execution Record? | No |
| 3 | Did this review's author participate in REQ-12214/RCR-007 scope derivation? | No |
| 4 | Did this review's author write IR-094? | No |
| 5 | Did this review's author write any prior ET-068-related document? | No |
| 6 | Does this review's author have transcript continuity with the session that authored ET-068 or IR-094? | No — separate session; no chat summary, agent memory, or Completion Report was relied upon as fact; every claim below was re-derived from repository files and freshly executed commands |

**Gate passed. All six answers are No.** Proceeding.

## 2. Repository Baseline (independently re-derived)

| Check | Observed |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `061be140772f97cc939826745fd82445841ee022` |
| HEAD subject | `docs(et-068): define release artifact and checksum publication strategy` |
| HEAD parent | `25f632e2ec31bd10ff4e2da86ee7ba54b30ce289` (`docs(ir-093): independently review GOV-020 reconciliation`) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 52 ahead / 0 behind (`git rev-list --left-right --count HEAD...origin/main`) |
| `git status --short` | `?? wheelhouse/` only |
| `git diff --stat` / `git diff --cached --stat` | both empty |
| `git diff --check` | clean, exit 0 |
| Tags | `v0.1.0`, `v0.2.0` — no `v0.3.0` tag exists |

No divergence from ET-068's own disclosed baseline found. No Stop Condition triggered by Phase A.

## 3. ET-068 Commit Object Verification

`git cat-file -p 061be14` and `git show --name-status 061be14`, independently run:

| Field | Value |
|---|---|
| Tree | `6df2c6a00d260270fe11b6e39dc628c2a08c22c0` |
| Parent | `25f632e2ec31bd10ff4e2da86ee7ba54b30ce289` — single parent, linear, no merge |
| Author / Committer | `linterry0305-code <linterry0305@gmail.com>`, `2026-08-05 19:29:36 +0800`, identical author/committer timestamp |
| Subject | `docs(et-068): define release artifact and checksum publication strategy` |
| Files changed (`git show --name-status`) | Exactly 3, all Added: `tasks/ET-068-release-artifact-and-checksum-publication-strategy-execution-record.md`, `tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md`, `tasks/IR-094-et-068-release-artifact-and-checksum-publication-strategy-review.md` |
| Subsequent commits on `main` after `061be14` | None — `061be14` is `HEAD` |

**Verdict: matches ET-068's own disclosed commit boundary exactly (Work Order §6, Execution Record §5, §10). No undisclosed file in the commit.**

## 4. Authorized File Verification

Cross-checked against ET-068 Work Order §6 ("Only these three new files may be created... No other file may be created or modified"): the commit's file set (§3 above) is exactly those three paths, no more, no fewer. `git diff --name-only 25f632e..061be14 -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md adr/ desktop_app/ desktop_app.spec tests/ war_pro/ config/ schemas/ pyproject.toml evidence/` independently returns empty. `git log -1 --format=%H -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md adr/ desktop_app.spec pyproject.toml` resolves to `fdd7486` (the GOV-020 commit, two commits before `061be14`), confirming none of those files was touched by either the IR-093 commit or the ET-068 commit. **Authorized File Boundary respected exactly.**

## 5. Primary-source Citation Verification

Every material citation in ET-068's Execution Record §2/§3 was independently re-read against its primary source, not accepted from ET-068's own summary:

| Citation | ET-068's claim | Independently verified |
|---|---|---|
| ADR-0012 D4 | "distributed as `WAR-Pro-v0.3.0-windows-x64.zip`" | Verbatim match, `adr/ADR-0012-...md` line 35 |
| ADR-0012 D5 | "A SHA-256 checksum of the release zip/executable must be published" | Verbatim match, line 42 |
| ADR-0012 D12 | "this ADR requires that gate to exist; it does not itself define its exact checklist wording... left to the v0.3.0 Release Candidate work" | Verbatim match, line 58 |
| RCR-007 REQ-12214 | "The v0.3.0 release binary/zip SHALL be accompanied by a published SHA-256 checksum." | Verbatim match, `spec/04-requirements-catalog.md` line 42 |
| IR-058 §23 | RB-4 "SHA-256 checksum of the release binary — Standing, no binary"; RB-9 "Release gate discharge — Standing"; RB-10 "REQ-12214..REQ-12217 not implemented — Standing" | Verbatim match, `tasks/IR-058-...md` lines 402/407/408 |
| GOV-020 §8/§10/§12 | RB-10 narrowed to REQ-12214 only; RB-4/RB-9 unchanged, Standing; 557 passed / 7 skipped / 2 warnings | Verbatim match, `tasks/GOV-020-...-execution-record.md` lines 89–120, 169 |
| IR-093 | Organization-independent, reproduces 557/7/2, does not touch REQ-12214, commit `fdd74869a475c8949d208c34fb09440c3551d2ae` | Verbatim match, `tasks/IR-093-...md` (fully read, §10, §16, §17) |
| `spec/governance/release-readiness-checklist.md` Sections G/H | "identifies its version, target commit, and required artifacts"; "Approved for Release... push/publication authority explicitly granted before remote actions occur" | Verbatim match, lines 68, 75, 78 |
| `spec/governance/requirement-change-process.md` (informally "GOV-003") | "Raise an ADR if the change affects Architecture or a layer dependency; otherwise record the decision in the relevant specification revision" | Verbatim match, line 23; Document ID metadata confirms `GOV-003`, distinct from the file-based `tasks/GOV-003-...md` |
| `desktop_app.spec` | `EXE(..., exclude_binaries=True, name="WAR Pro", ...)` + `COLLECT(..., name="WAR Pro")`; header states artifact is "local verification evidence only, not a committed or released artifact" | Verbatim match, lines 52–79, header comment lines 16–18 |
| `evidence/et-066/provenance.json` / `sha256.json` | JSON evidence-contract precedent (`head_sha`, `python_version`, `pyinstaller_version`, `desktop_app_spec_sha256`, companion SHA-256-of-evidence file) | Confirmed, both files read in full, shape matches ET-068 §4.8/§4.15's generalization exactly |
| `tasks/RC-001`/`RA-001`/`RP-001`/`FR-001` | Exclusively v0.2.0-scoped; no v0.3.0 equivalent exists | Confirmed by direct read of each document's header metadata |
| Traceability Matrix GOV-008 (current text) | RB-4/RB-9 Standing, RB-10 narrowed to REQ-12214 only, "Release blocking: Yes" retained | Verbatim match, `spec/governance/traceability-matrix.md` lines 403–407 (current, unmodified by ET-068) |

Also independently verified: `tasks/ET-031-...md`, `tasks/ET-035-...md` (both Closed, IR-026/IR-030 approved, "Documentation and evidence-policy definition only" scope, matching ET-068's cited precedent role), `tasks/ET-067-...md` and `tasks/IR-090-...md` (ET-067 Closed at organization-independent tier, IR-090 Approved, no Defect — the direct structural twin ET-068 claims), `tasks/IR-030-...md` (Approved — ET-035 Closed).

**No citation found inaccurate, fabricated, or materially mischaracterized. No duplicate strategy document found**: `grep -rliE "release artifact.{0,20}checksum|checksum.{0,20}publication strategy" tasks/ adr/ spec/`, independently re-run, returns only ET-068's own two files, IR-094, and two incidental phrase co-occurrences (`tasks/GOV-015-...-work-order.md`'s Forbidden-list item; `tasks/IR-080-...md`'s RB-1-scope coverage note) — neither is a competing strategy document.

## 6. Six Strategy Decision Assessments

**1. Canonical Release Artifact.** Supported by ADR-0012 D4 (which names the exact filename `WAR-Pro-v0.3.0-windows-x64.zip`) and D5 ("checksum of the release zip/executable" — both forms already contemplated together). No installer is introduced (checked: ADR-0012 registers none, and ET-068 §4.2 explicitly disclaims one). Filename is consistent with D4 verbatim. The ZIP-as-canonical / EXE-as-internal-entry-point framing is the only coherent reading given `--onedir` packaging (a directory tree cannot itself be a single GitHub Release download asset without archiving). No hidden installer assumption or filename inconsistency found. **Sound.**

**2. Checksum Coverage.** REQ-12214's text ("binary/zip") is genuinely ambiguous between "binary OR zip" and "binary AND zip." ET-068 §4.4 resolves this by publishing SHA-256 for both, explicitly disclosed as a judgment call rather than asserted as the only possible reading (mirroring GOV-020's own RB-6/RB-7 disclosure discipline, independently confirmed in §5 above). This is not a silent expansion into a new formal Requirement — no new Requirement ID or Release Blocker is created (independently confirmed, §7 below), and covering both readings is strictly more conservative than choosing one and leaving the other unaddressed. **Reasonable, adequately disclosed, not an unsupported requirement expansion.**

**3. Artifact Freeze Point.** §4.7 fixes the freeze at Build Output (immediately after one PyInstaller invocation plus one zip step), requiring hash re-verification (recomputed, not merely re-read) before any future publication. Because the artifact is deliberately built and frozen exactly once per release cycle — with any defect requiring a full restart from a fresh PyInstaller invocation rather than in-place patching — byte-identity from build through publication is structurally guaranteed by the "never rebuild, always discard-and-restart" rule, not merely asserted. One genuine but minor gap: the Strategy does not name the exact zip-construction tool/command (e.g., Python `zipfile` vs. PowerShell `Compress-Archive`) as its own explicit provenance field, though §4.8's "exact build command invoked" field could be read to cover it only if a future build ET interprets it broadly. This does not undermine the freeze-point guarantee itself, since re-verification hashes the one physical file already produced, not a re-run of the zip step. **Classified as an acceptable engineering detail bordering on Observation, not a Minor Nonconformance or Defect** — noted in §10 below.

**4. Publication Form.** `WAR-Pro-v0.3.0-SHA256SUMS.txt`, `sha256sum`-compatible two-line format, UTF-8/no-BOM/LF-only encoding, mirrored into Release Notes, retained as repo evidence, binaries themselves never committed. This is complete enough that a future engineering agent does not need to invent format, encoding, or retention policy — every element Phase D asks about (format, compatibility, duplication, retention, encoding, newline, determinism) is explicitly answered in §4.6/§4.13/§4.15–4.16. **Complete.**

**5. Work Decomposition.** Two ETs (Build; Checksum-Generation-and-Publication-Prep) genuinely improve auditability and rollback simplicity, and mirror the repo's own acquisition/consolidation precedent (ET-033/ET-037-038) and packaging-spec/build-execution precedent (ET-062/future). **However, a real specification gap exists**: ET-068 establishes the *rule* that the second ET must hash "the exact frozen artifacts from (a)" but does not define the *physical handoff mechanism* — where the frozen ZIP/EXE bytes reside between the first ET's closure and the second ET's start, given `build/`/`dist/` are `.gitignore`-excluded and binaries are "never committed to the Repository" (§4.15). Nothing in ET-068 requires the second ET to cross-verify the artifact it is about to hash against the first ET's recorded provenance (commit, spec hash, byte size) before hashing — the instruction is "compute SHA-256 over the exact frozen artifacts from (a)," which presumes but does not enforce identity. This is mitigated (not eliminated) by the fact that a missing/altered artifact would either fail outright (nothing to hash) or be caught at the mandatory pre-publication re-verification (§4.7). **This is a genuine, non-blocking Observation, not a Defect** — see §10 below.

**6. Release Gate Relationship.** §4.18's five-item non-collapsing structure (REQ-12214 completion / RB-4 discharge / RB-10 discharge / RB-9 discharge / publication authorization) was independently cross-checked against IR-058 §23's original RB-10 aggregate definition, GOV-018 §8's aggregation-logic precedent, and the Release Readiness Checklist's own Section H requirements — all four items are correctly kept non-implying, and RB-10's "requires REQ-12214 AND REQ-12216" framing matches GOV-020's own current text (§5 table above) exactly, including the correct note that REQ-12216 is only "engineering-complete, release-unverified," not itself fully resolved. **No overclaim or automatic-implication error found.**

## 7. Strategy Completeness

All twenty required elements (Work Order §5) are present and, with the one qualification noted in §6.3/§6.5 above, operationally defined — each names a concrete artifact, format, or procedure rather than merely naming a concept. No element is named-but-undefined at a level that would block a future engineering agent from acting, except the artifact-handoff mechanism (§6.5), which ET-068 itself implicitly defers to the future Build ET's own Work Order (consistent with ET-068 being a documentation-only Strategy rather than an implementation spec for that future ET).

## 8. Architecture / Requirements / Traceability Assessment

Independently confirmed via §3/§4/§5 above: no architecture change (`adr/` untouched since `fdd7486`); no ADR triggered (cross-checked against `spec/governance/requirement-change-process.md`'s own rule — this Strategy defines evidence/naming/process rules only, not an architecture or layer-dependency change); no Requirement created, changed, or renumbered (REQ-12201..12222's Normative Requirements table row is untouched by any commit after `fdd7486`); no Catalog/Matrix modification by the ET-068 commit; no Release Blocker state change (RB-4/RB-9/RB-10 remain exactly as GOV-020 left them, independently re-read in §5); no product-code or packaging-spec modification (`desktop_app.spec` untouched since `fdd7486`); no hidden release-policy requirement is presented as existing fact — every genuinely novel decision (dual checksum coverage, Build-Output freeze point) is explicitly disclosed as a decision this ET makes, not asserted as pre-existing rule. ET-068's disclosed governance decisions are structurally consistent with the ET-031/ET-035/ET-067 documentation-only-strategy precedent (all three independently confirmed Closed/Approved with the identical "Documentation and evidence-policy definition only" scope framing).

## 9. Future Engineering Executability

A future Work Order can unambiguously answer: exact artifact (`WAR-Pro-v0.3.0-windows-x64.zip` + `WAR Pro.exe`), exact filenames (§4.12–4.13), exact build environment binding (§4.9–4.11), exact ZIP/checksum targets (§4.4), exact checksum-file format (§4.6), exact evidence files (§4.15), exact freeze/no-rebuild rule (§4.7), what stays outside the repo (binaries, §4.15) vs. what is committed (provenance JSON, manifest text, `sha256.json`), when independent review occurs (after each of the two decomposed ETs is Closed, per §4.21's own two-stage pattern and the ET-067/IR-089/IR-090 precedent it follows), and that tag/Release remains forbidden until Section H of the Release Readiness Checklist is separately satisfied (§4.17). **One item requires a not-yet-made operational decision, not a governance decision**: the exact artifact storage/handoff mechanism between the Build ET and the Checksum-Generation ET (§6.5 above) — this is appropriately left to the future Build ET's own Work Order rather than being a gap in ET-068 itself, since ET-068 is scoped as a Strategy, not an implementation plan for either future ET.

## 10. Findings

| # | Severity | Finding |
|---|---|---|
| F-1 | Informational | Repository baseline, commit object, Authorized File Boundary, and every checked primary-source citation match ET-068's own disclosed claims exactly; no discrepancy found in Phases A–C. |
| F-2 | Observation (non-blocking) | §4.4's dual ZIP+EXE checksum coverage is a disclosed judgment call resolving REQ-12214's ambiguous "binary/zip" wording; reasonable and adequately disclosed, but — mirroring IR-093's own treatment of REQ-12216's compound-text ambiguity — a future RCR/ADR clarification of REQ-12214's wording would remove the need for each successive review to re-derive this reading independently. |
| F-3 | Observation (non-blocking) | §4.21's two-ET Work Decomposition (Decision 5) states the rule that the second ET must use "the exact frozen artifacts from" the first, but does not itself specify (a) the physical persistence/handoff mechanism for the artifact bytes between the two ETs' work sessions, given `build/`/`dist/` are gitignored and binaries are never committed, or (b) an explicit pre-hash cross-verification step tying the artifact about to be hashed back to the first ET's recorded provenance (commit, spec hash, byte size). Not a Defect in ET-068 itself — appropriately deferred to the future Build ET's own Work Order — but should be explicitly resolved before that future ET is authorized, not left implicit. |
| F-4 | Observation (non-blocking) | §4.7/§4.8 do not name the exact zip-construction tool/command as its own explicit provenance field; likely already coverable under §4.8's general "exact build command invoked" field, but not unambiguously so. Recommended, not required: a future build ET's Work Order should explicitly record the zip-construction command/tool used. |
| F-5 | Informational | IR-094's own self-disclosed limitation ("this review did not itself re-execute pytest a second time") is resolved by this review's independent fresh execution (§13 below), which reproduces the identical figures. |

No Minor Nonconformance, Major Nonconformance, Defect, or Blocking Finding identified.

## 11. Final Decision

```
IR-095 Decision: Approved with Observation
```

**Basis.** Every material claim in ET-068's Work Order and Execution Record — repository baseline, commit boundary, Authorized File Boundary, all twenty required elements, all six named Strategy Decisions, and the twenty-plus primary-source citations underpinning them — was independently re-derived from primary sources this session and found accurate. No Defect, no undisclosed judgment call, no overclaim of REQ-12214/RB-4/RB-9/RB-10 status, no architecture or requirements change. The two substantive Observations (F-3, F-4) concern operational specificity for *future* engineering ETs this Strategy authorizes the shape of, not a flaw in ET-068's own governance-text scope, and do not disturb this Approval.

## 12. Remediation Determination

**No remediation required of ET-068 itself.** F-2 through F-4 are recommendations directed at future RCR/ADR/ET work (the Build ET, the Checksum-Generation ET, and a possible future REQ-12214 wording clarification), not at ET-068 or this review. ET-068 **may govern** the future Release Candidate Artifact Build ET and Checksum Generation and Publication Preparation ET described in its own §4.21, subject to those future ETs' own Work Orders explicitly resolving F-3's handoff-mechanism gap before relying on §4.7's freeze-point guarantee.

**What this review does not prove**: does not prove v0.3.0 is release-ready — it is not, and no document in this repository claims it is. Does not implement, scope, or start REQ-12214 engineering work. Does not discharge RB-4, RB-9, or RB-10. Does not start any Release Candidate, build, checksum, tag, or publication action. Does not resolve REQ-12214's "binary/zip" ambiguity definitively — only assesses ET-068's disclosed dual-coverage reading as reasonable. Does not close any future GOV cycle.

## 13. Fresh Validation (independently executed this session)

```
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```
**557 passed, 7 skipped, 2 warnings** — the two warnings are the pre-existing `jsonschema.RefResolver` `DeprecationWarning`s from `tests/test_knowledge_repository_runtime.py:7`, unrelated to ET-068. Identical to ET-068 Execution Record §6, GOV-020 §12, and IR-093 §10's own freshly-executed figures.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0.

Citation verification: performed in §5 above — no discrepancy found. Authorized File Boundary verification: performed in §4 above — respected exactly. Prohibited-claim search: independently grepped ET-068's Work Order and Execution Record for "REQ-12214 implemented," "checksum generated," "artifact built," "RB-4 discharged," "RB-9 discharged," "RB-10 discharged," "release-ready," "published" — none found asserted as an accomplished fact; all such phrases appear only in the Work Order's own §9 Prohibited-language list or in negated/disclaimed form. Terminology consistency: §4.1's six defined terms (Release Artifact, Canonical Release Artifact, Freeze Point, Provenance, Checksum Manifest, Release Candidate, Publication) are used consistently throughout §4.2–§4.21, no drift found.

## 14. IR Document ID and Path

`ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-093` (pre-existing, before this document). Independently confirmed no `IR-094` collision issue since IR-094 already exists (created by ET-068 itself) — the next free identifier is **IR-095**. Confirmed free by direct listing before creation: no `tasks/IR-095*` or `tasks/IR-096*` file existed prior to this review.

**Path:** `tasks/IR-095-organization-independent-review-of-et-068-release-artifact-and-checksum-strategy.md`

## Traceability

IR-095 (this review — organization-independent); ET-068 (Work Order, Execution Record, both objects under review, unmodified by this review), commit `061be140772f97cc939826745fd82445841ee022`; IR-094 (session-level, unmodified, self-disclosed as not organization-independent — this review supplies that missing tier); IR-093 (organization-independent, Approved with Observation, no Defect, commit `25f632e2ec31bd10ff4e2da86ee7ba54b30ce289`, independently re-confirmed unmodified); GOV-020 (unmodified) — RB-10 narrowing, RB-4/RB-9 standing; IR-058 §23 (unmodified) — RB-4/RB-9/RB-10 original definitions; ADR-0012 (Accepted, unmodified) D4/D5/D12; RCR-007 (Approved, unmodified) REQ-12214; ET-031/ET-035/ET-067 (all unmodified) — documentation-only-strategy precedent, independently re-confirmed; `spec/governance/release-readiness-checklist.md` (unmodified) Sections G/H; `desktop_app.spec` (unmodified); a future Release Candidate Artifact Build ET and Checksum Generation and Publication Preparation ET (§4.21) — explicitly not started, not scoped, not authorized by this review; REQ-12214 (explicitly not implemented, not started by this review); RB-4/RB-9/RB-10 (explicitly not discharged by this review).
