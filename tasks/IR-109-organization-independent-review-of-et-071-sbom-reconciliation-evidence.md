# IR-109 — Organization-Independent Review of ET-071 (SBOM Reconciliation Evidence)

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-07 |
| Review type | Organization-Independent Governance Review of ET-071 |
| Object under review | ET-071 Work Order, ET-071 Execution Record, `evidence/et-071/**`, IR-108 (session-level, not independent), commit `4a389a8fd16f1b471d7a51490ce1e2463a3c4b4b` |
| Reviewer posture | Every substantive claim below was independently re-derived from primary sources (git objects, freshly re-hashed files, freshly re-parsed JSON, a freshly re-run overlap computation, a freshly re-run test suite) in this review pass. ET-071's Work Order, Execution Record, and IR-108 are treated as claims to verify, not as authority. |
| Fresh-session discipline | This is a new session with no transcript continuity to ET-071's own authoring session. Nothing below is carried over from the Mission prompt's own framing or from agent memory; every fact was re-derived directly from the Repository this session. |

## 0. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did this session author ET-071? | **No** |
| 2 | Did this session author its Work Order? | **No** |
| 3 | Did this session author its Execution Record? | **No** |
| 4 | Did this session author IR-108? | **No** |
| 5 | Did this session create the composite index? | **No** |
| 6 | Did this session create the human-readable reconciliation record? | **No** |
| 7 | Did this session perform the overlap comparison in the ET-071 execution session? | **No** — the overlap comparison recorded in §9 below was computed independently, fresh, in this session |
| 8 | Did this session participate in the prior RB-7 Scope Derivation? | **No** |
| 9 | Does this session have transcript continuity with ET-071 execution? | **No** |
| 10 | Does this session already know ET-071's conclusions from agent memory rather than Repository evidence? | **No** — every figure below was re-derived from the Repository this session, not recalled |

**All answers No. Independence Gate passed. Proceeding.**

## 1. Repository Baseline (independently re-derived)

| Check | Result |
|---|---|
| `git rev-parse --show-toplevel` | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| `git branch --show-current` | `main` |
| `git rev-parse HEAD` | `4a389a8fd16f1b471d7a51490ce1e2463a3c4b4b` |
| HEAD subject | `docs(et-071): reconcile runtime-closure and packaging-time SBOM evidence for RB-7` |
| Parent | `33368b918aefc905ad20b06f21c3f592a8cce542` (single parent, linear — confirmed via `git cat-file -p`) |
| `git rev-parse origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind (`origin/main...HEAD`) | `0` behind / `66` ahead |
| Local tags | `v0.1.0`, `v0.2.0` |
| Remote tags (`git ls-remote --tags origin`) | `v0.1.0`, `v0.2.0` — identical set, no `v0.3.0`, no unexpected tag |
| Working tree (`git status --porcelain=v2`) | `?? wheelhouse/` only |
| `git diff --check` | clean, exit 0 |

**On the 66-commit drift**: this is explained, not unexplained. `git log --oneline -20` shows an unbroken, self-consistent ET/IR/GOV chain (ET-070→IR-099→GOV-021→IR-101→GOV-022→IR-103→GOV-023→IR-105→RR-002→IR-107→ET-071→IR-108, ending at HEAD) with no gap, no orphaned commit, and no tag or release action anywhere in it. Both local tags are present and identical to origin's tags. No Stop Condition triggered at this gate.

## 2. ET-071 Commit Object Verification

| Check | Result |
|---|---|
| Full SHA | `4a389a8fd16f1b471d7a51490ce1e2463a3c4b4b` |
| Parent | `33368b918aefc905ad20b06f21c3f592a8cce542` — single-parent, confirmed |
| Changed files (`git diff-tree --no-commit-id --name-status -r`) | Exactly 7, all Added: `evidence/et-071/fresh-validation-evidence.txt`, `evidence/et-071/sbom-composite-index.json`, `evidence/et-071/sbom-reconciliation.md`, `evidence/et-071/sha256.json`, `tasks/ET-071-sbom-reconciliation-evidence-execution-record.md`, `tasks/ET-071-sbom-reconciliation-evidence-work-order.md`, `tasks/IR-108-et-071-sbom-reconciliation-evidence-session-level-review.md` |
| File modes | All `100644` (regular, non-executable) |
| Binary exclusion | All 7 files confirmed text (Markdown/JSON/plain text) by direct read |
| Original-SBOM modification | **None** — `evidence/et-034/**` and `evidence/et-066-r1/**` do not appear anywhere in this commit's changed-file set |

**Verdict: commit exactly matches the Authorized File Boundary the Work Order (§15) and Execution Record (§15) both declare. No Major Finding.**

## 3. Work Order Integrity

Independently read `tasks/ET-071-sbom-reconciliation-evidence-work-order.md` in full. Confirmed present and internally consistent: scope stated as "reconciliation evidence only... No physical merge, no re-scan, no rebuild, no RB-7 discharge" (§ header); explicit Stop Conditions (§17); an Authorized File Boundary naming exactly the 7 files that appear in the commit (§15, cross-checked against §2 above — **exact match**); Acceptance Criteria (§16) and a Commit Boundary (§20) gating the commit on all criteria being met. The Execution Record (`tasks/ET-071-sbom-reconciliation-evidence-execution-record.md`) tracks the Work Order section-for-section and reports the same figures throughout (component counts, hash values, test baseline). **No inconsistency found between Work Order and Execution Record.**

## 4. Runtime SBOM — Independent Verification

Freshly inspected `evidence/et-034/requirements-et026.sbom.json` this session, independent of ET-071's own claims:

| Check | Independently re-derived result | Matches ET-071's claim |
|---|---|---|
| SHA-256 (`sha256sum`, this session) | `f8bedcc9c0d1e3a3c203ed91403953023d931099fdb8f936599113339e2de8bb` | Yes — matches `evidence/et-034/sha256.json`'s recorded value (`F8BEDCC9...`, case-insensitive) and ET-071's own recorded figure |
| JSON validity | Parses cleanly (`json.load`) | Yes |
| Syft metadata | `descriptor.name = "syft"`, `descriptor.version = "1.44.0"`, `schema.version = "16.1.3"` | Yes |
| Component count (`artifacts[]`, freshly parsed) | **8** | Yes |
| Component names/versions | `attrs 26.1.0`, `jsonschema 4.26.0`, `jsonschema-specifications 2025.9.1`, `referencing 0.37.0`, `rfc3339-validator 0.1.4`, `rpds-py 2026.6.3`, `six 1.17.0`, `typing-extensions 4.16.0` | Yes, exact match |
| Source-manifest binding | SBOM's own `source` field references `requirements-et026.txt`, `sha256:490afa2a...` | Yes |
| Source-manifest SHA-256 (fresh) | `490afa2ae939901d0b96b7df8d7d1a320df15e6f435f8c83f6f253bfaef079f4` — matches recorded value | Yes |

**No mismatch. The 8-component runtime figure is independently confirmed, not accepted on ET-071's word.**

## 5. Packaging-Time SBOM — Independent Verification

Freshly inspected `evidence/et-066-r1/packaging-time-dependencies.sbom.json` this session:

| Check | Independently re-derived result | Matches ET-071's claim |
|---|---|---|
| SHA-256 (fresh) | `699bfaae27515609c43670440c624c6ff3686798ceaacd839a86d1360e87abb6` | Yes — matches `evidence/et-066-r1/sha256.json` |
| JSON validity | Parses cleanly | Yes |
| Syft metadata | `syft` `1.44.0`, schema `16.1.3` — identical tool/schema to the runtime SBOM | Yes |
| Component count (freshly parsed) | **7** | Yes |
| Component names/versions | `altgraph 0.17.5`, `packaging 26.2`, `pefile 2024.8.26`, `pyinstaller 6.21.0`, `pyinstaller-hooks-contrib 2026.6`, `pywin32-ctypes 0.2.3`, `setuptools 83.0.0` | Yes, exact match |
| Source-manifest identity | SBOM's `source` field references a companion `requirements.txt`, `sha256:e50b25fa...`; independently confirmed `evidence/et-066-r1/requirements.txt` and `evidence/et-066-r1/packaging-time-dependencies.txt` are byte-identical (same hash) | Yes — matches ET-071's disclosed "Syft input note" |

**No mismatch. The 7-component packaging-time figure is independently confirmed, not accepted on ET-071's word.**

## 6. Manifest Currency Audit

**Runtime**: `pyproject.toml`'s `dependencies` list (8 entries, exact pins) independently diffed against `requirements-et026.txt` (8 entries) this session — **identical package/version set**: `jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0`, `rpds-py==2026.6.3`, `typing-extensions==4.16.0`, `rfc3339-validator==0.1.4`, `six==1.17.0`. No drift.

**Packaging**: `evidence/et-066-r1/packaging-time-dependencies.txt` has no `pyproject.toml` counterpart by design (ADR-0012 D5 — a PyInstaller build-toolchain closure, not a runtime dependency). Independently confirmed this file is unchanged since ET-066-R1 (file present, hash matches `evidence/et-066-r1/sha256.json` §4–5 above).

**Neither SBOM is stale. No Major Finding required on this basis.**

## 7. Component Comparison — Independently Re-Computed

Ran a fresh, name-normalized (lowercased) programmatic comparison of both SBOMs' `artifacts[]` arrays this session, not reading ET-071's stated result as authoritative:

| Metric | Independently computed | Matches ET-071's claim |
|---|---|---|
| Total unique components | 15 (8 + 7) | Yes |
| Intersection | `[]` (0) | Yes |
| Runtime-only | `attrs`, `jsonschema`, `jsonschema-specifications`, `referencing`, `rfc3339-validator`, `rpds-py`, `six`, `typing-extensions` | Yes |
| Packaging-only | `altgraph`, `packaging`, `pefile`, `pyinstaller`, `pyinstaller-hooks-contrib`, `pywin32-ctypes`, `setuptools` | Yes |
| Version conflicts | `[]` (0) | Yes |

**ET-071's "zero overlap" claim holds under independent re-computation. No Major Finding.**

## 8. Composite Index Audit

Freshly read `evidence/et-071/sbom-composite-index.json` this session:

- **Valid JSON** — parses cleanly.
- **Every referenced path exists**: `evidence/et-034/requirements-et026.sbom.json`, `requirements-et026.txt`, `evidence/et-066-r1/packaging-time-dependencies.sbom.json`, `evidence/et-066-r1/packaging-time-dependencies.txt` — all confirmed present.
- **Every recorded hash matches** the fresh recomputation in §4–§6 above, for all four referenced files.
- **Every component in `component_inventory` exists in its source SBOM** — cross-checked all 15 entries (8 `runtime` + 7 `packaging_time`) against the independently parsed `artifacts[]` arrays in §4–§5: exact match, no invented component, no omitted component, no hidden duplicate.
- **Scope tagging correct** — every entry carries an explicit `scope` field (`runtime` or `packaging-time`); no flattened list.
- **Counts correct** — `runtime_component_count: 8`, `packaging_time_component_count: 7`, `total_component_count: 15`, all independently confirmed.
- **Provenance preserved** — both `sources` objects reference the original SBOM files by path/hash only; neither original file's `artifacts[]` content is copied into the composite index (independently confirmed by direct comparison: the composite index's `component_inventory` carries only `name`/`version`/`scope`, materially smaller than either source SBOM's full Syft output).
- **Self-hash check**: `evidence/et-071/sbom-composite-index.json` freshly hashed this session as `e8f14fb8dd00e045c95cfb8867d4a032750b670e3bd8226a5940cc0de4472269`, matching `evidence/et-071/sha256.json`'s recorded value exactly.

**The machine-readable index reconstructs correctly back to both original SBOMs. No Major Finding.**

## 9. Human-Readable Reconciliation Audit

Freshly read `evidence/et-071/sbom-reconciliation.md` this session:

- Source scopes (runtime vs. packaging-time, governing ADR/RCR for each) accurately described, matching §4–§6 above.
- Governing ADR/RCR citations (ADR-0008/RCR-001 for runtime; ADR-0012/RCR-007 for packaging-time) independently spot-checked against `pyproject.toml`'s own header comment and `tasks/GOV-020-...md` — accurate.
- Overlap claim (§10, zero intersection) matches §7 above exactly.
- Manifest-current claim matches §6 above exactly.
- Component counts (8, 7, 15) match §4–§7 above exactly.
- **No binary-level SBOM overclaim, no vulnerability-scan overclaim, no "unified physical SBOM" overclaim found** — independently `grep`-equivalent-searched (direct read) for "complete binary SBOM," "exhaustive binary inventory," "full executable SBOM," "RB-7 discharged," "release-ready": every occurrence is inside the explicit "Not claimed" list or an explicit non-claim sentence, never asserted as an accomplished fact.
- Self-hash independently confirmed (`bc93d9bb...`) matches `evidence/et-071/sha256.json`.

**No overclaim found. No Major Finding.**

## 10. Coverage / Limitation Assessment

**Covered** (independently confirmed as truthfully scoped): the 8-package runtime dependency closure; the 7-package packaging-time dependency closure — both Python-package-level Syft catalogs, nothing more.

**Not covered / not claimed** (independently confirmed absent from any affirmative claim): compiled-EXE byte-level SBOM; PyInstaller bootloader binary inventory; bundled native-component exhaustive inventory beyond the two Syft-cataloged closures; binary vulnerability scan; exhaustive binary inventory.

**Independent answer to the governing question**: Yes — this evidence truthfully supports a "two dependency-closure SBOM reconciliation" claim (runtime + packaging-time, Python-package level) and does **not** claim, anywhere, a full binary SBOM. The Coverage Statement's "Not claimed" list is reproduced verbatim and consistently across both evidence files and independently confirmed accurate.

## 11. RB-7 Governing Criterion Review

Freshly re-read `tasks/IR-058-gov-010-independent-governance-closure-review.md` §23 (RB-7 origin row: **"RB-7 | SBOM | Standing — no artifact exists"**), `tasks/GOV-020-...execution-record.md` §7 (verbatim: *"a packaging-time-only SBOM does not satisfy RB-7. RB-7 remains Standing,"* naming the exact gap: *"no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement"*), and `tasks/IR-093-...md` §7/§15 (independent confirmation of that gap as *"reasonable, correctly conservative"*). ET-071's own citation of these three sources, independently re-checked against the primary text, is accurate — not a paraphrase drift.

**Independent answer to the governing question — "Is ET-071 technically sufficient evidence for a future GOV cycle to consider RB-7 disposition?"**: **Yes.** ET-071 produces exactly the reconciliation artifact GOV-020 §7 named as missing — a scope-preserving, hash-verified, cross-compared statement covering both pre-existing SBOMs — without physically merging them and without overclaiming binary-level coverage. It is sufficient as an **input** to a future GOV cycle's own disposition decision. It does not itself make that disposition decision, and this review does not make it either.

## 12. RB-6 Boundary

Independently confirmed: ET-071 does not reopen or expand RB-6. Grype was not re-run (`evidence/et-034/requirements-et026.grype.json` and `evidence/et-066-r1/packaging-time-dependencies.grype.json` independently re-parsed this session — `matches: []` in both, 0 each — referenced by path only in both new evidence files, not re-summarized in new severity terms). No claim that the compiled binary was security-scanned appears anywhere in the new files.

## 13. `pyproject.toml` Version Handling

Freshly confirmed `pyproject.toml` `version = "0.2.0"`, unchanged (file does not appear in the commit's changed-file set, §2 above). ET-071's separation of dependency-closure identity (bound to manifest SHA-256) from the `pyproject.toml` version string is reasonable: no primary document in this Repository was found, this session, mandating the two track together, and this Repository's own v0.3.0-cycle ETs (ET-068 through ET-070, IR-107) consistently apply the same separation. **No version was modified by ET-071.**

## 14. Frozen Artifact Boundary

Independently searched the repository tree this session for ZIP/EXE/`dist/`/`build/` artifacts: none found outside `.venv/Scripts/*.exe` (pre-existing Python tooling, not a release artifact, not touched by this commit). No PyInstaller invocation appears anywhere in ET-071's diff or evidence files. `git diff-tree` (§2 above) confirms no file outside `tasks/` and `evidence/et-071/` was touched.

## 15. State-Preservation Audit

Independently confirmed via the commit's exact changed-file set (§2) and a fresh `git diff --name-only` scan for `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, every `adr/*`, every `tasks/RCR-*`, `pyproject.toml`, `desktop_app/**`, `war_pro/**`, `tests/**`: **empty — none modified.** RB-7 remains Standing after this commit, unchanged from before it (§11). No Requirement or other RB status was altered by ET-071.

## 16. IR-108 Review

Freshly read `tasks/IR-108-et-071-sbom-reconciliation-evidence-session-level-review.md` in full. Its own §0 Independence Disclosure correctly states it is same-session with ET-071's authoring and explicitly **not** organization-independent, and explicitly does not claim to fulfil ET-071's eventual organization-independent-review requirement. Its Decision ("Approved — session-level only, NOT organization-independent") is consistent with the evidence this review (IR-109) independently re-derived above. Its one finding, **K-1** (disclosed, non-blocking: zero-overlap result could be mistaken by a future reader for "analysis not performed" rather than "analysis performed, result happens to be zero") is reasonable — independently re-confirmed in this review (§7 above: the overlap computation was in fact performed, fresh, twice now — once by ET-071/IR-108, once independently by this review) — and correctly non-blocking. No scope limitation was found omitted from IR-108's disclosure.

## 17. Fresh Validation (this review's own, independent of ET-071's recorded figures)

| Check | Independently re-run result | Matches ET-071/IR-108's recorded figure |
|---|---|---|
| Runtime SBOM SHA-256 | `f8bedcc9c0d1e3a3c203ed91403953023d931099fdb8f936599113339e2de8bb` | Yes |
| Packaging SBOM SHA-256 | `699bfaae27515609c43670440c624c6ff3686798ceaacd839a86d1360e87abb6` | Yes |
| Runtime manifest SHA-256 | `490afa2ae939901d0b96b7df8d7d1a320df15e6f435f8c83f6f253bfaef079f4` | Yes |
| Packaging manifest SHA-256 | `e50b25fa8f7826e9087d062a24ea7d4dcec374c9a09adbdd6ce83bfdfbb4b272` | Yes |
| ET-071's own 3 evidence-file hashes (`sbom-reconciliation.md`, `sbom-composite-index.json`, `fresh-validation-evidence.txt`) | Independently re-hashed, all 3 match `evidence/et-071/sha256.json` exactly | Yes |
| JSON parse (both source SBOMs, composite index) | All 3 parse cleanly | Yes |
| Component recount | 8 runtime, 7 packaging-time | Yes |
| Overlap comparison | intersection 0, conflicts 0 | Yes |
| Composite-index validation | paths resolve, hashes match, all 15 components accounted for | Yes |
| Citation/path resolution | all cited file paths in Work Order/Execution Record/evidence files exist | Yes |
| `git diff --check` | clean, exit 0 | Yes |
| `pip check` (`.venv`, independently activated this session) | `No broken requirements found.` | Yes |
| `pytest -q -p no:cacheprovider` (independently re-run this session) | **557 passed, 7 skipped, 2 warnings** | Yes — identical to the recorded baseline |
| No binary tracked | Confirmed — all `evidence/et-071/*` are text/JSON/Markdown | Yes |
| Tag change | None — `v0.1.0`, `v0.2.0` only, before and after this review's own work | Yes |
| Push | None performed by this review | — |
| GitHub Release | None found, none performed | — |

**All fresh-validation figures independently reproduced. No undisclosed discrepancy.**

## 18. Ranked Findings

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| K-1 (carried forward from IR-108, independently re-confirmed) | Low, disclosed | Evidence-clarity | No | Zero-overlap result is correct and was independently re-computed twice more in this review (§7, §17); a future reader unfamiliar with the two closures' disjoint purposes could mistake it for an unperformed analysis. Both evidence files already disclose the computation method explicitly. No action required beyond what is already disclosed. |

No Informational, Observation, Minor Nonconformance, Major Nonconformance, or Blocking Finding was independently identified in: Work Order integrity, source SBOM identity, manifest currency, component inventory accuracy, overlap accuracy, composite-index correctness, coverage truthfulness, limitation adequacy, RB-7 future-use suitability, or state preservation.

This review is classified **Approved with Observation** rather than a plain **Approved** solely to carry K-1 forward into the permanent record with independent re-confirmation, matching this Repository's own established practice (e.g. IR-096 K-1, IR-098 K-1) of surfacing a disclosed, non-blocking item explicitly rather than silently dropping it once independently re-verified.

## 19. Final Decision

```
ET-071: Approved with Observation (Organization-Independent)
```

1. **Is ET-071's evidence accurate?** Yes — every hash, component count, overlap figure, and citation was independently re-derived this session and matches exactly.
2. **Is the composite reconciliation sufficiently auditable?** Yes — the composite index resolves to both original SBOMs by path and hash, with no invented, omitted, or hidden-duplicate component, and full scope tagging.
3. **Is there no hidden coverage gap?** Confirmed — the Coverage Statement's "Not claimed" list is accurate and consistently applied; no overclaim phrase found anywhere in the new evidence.
4. **Is this evidence suitable as a formal input to a future RB-7 GOV disposition?** Yes, subject to the Remediation Determination below.
5. **Is remediation required?** No blocking remediation. K-1 (§18) is disclosed and non-blocking; no other finding was raised.

**Approval here does not mean**: RB-7 discharged; v0.3.0 release-ready; the compiled binary fully inventoried; the compiled binary vulnerability-scanned. None of these is claimed by ET-071, IR-108, or this review.

## 20. Remediation Determination

None required. K-1 remains a disclosed, non-blocking observation carried forward for a future reader's benefit, consistent with this Repository's precedent (IR-096, IR-098).

## 21. Future RB-7 GOV Eligibility

This review's independent confirmation satisfies ET-071's own Work Order §19 requirement ("a future, separate session must independently re-hash both source SBOMs, reconstruct both component lists, re-verify manifest currency, independently re-run the overlap comparison, re-verify the composite index's internal consistency, and audit the limitation wording, before RB-7's Standing status is reconsidered by any GOV cycle"). All of those steps were performed in this review (§4–§10, §17). **ET-071's reconciliation evidence is now eligible to be cited as input to a future GOV cycle's own RB-7 disposition decision.** This review does not itself convene that GOV cycle, does not discharge RB-7, and does not declare v0.3.0 release-ready.

## Explicit Non-Actions

| Non-action | Confirmed |
|---|---|
| Either original SBOM file, either source manifest, `pyproject.toml`, ET-071's own evidence files, production code, tests, ADR, RCR, Catalog, or Matrix modified | **No** |
| Requirements Catalog or Traceability Matrix entry changed | **No** |
| RB-7 declared discharged, narrowed, or reinterpreted | **No** |
| RB-6, RB-9, or REQ-12216 declared changed | **No** |
| v0.3.0 declared release-ready or released | **No** |
| GOV reconciliation for RB-7 started | **No** |
| Grype or Syft re-run | **No** |
| Frozen v0.3.0 artifact or staging tree read, hashed, or modified | **No** |
| PyInstaller invoked, binary rebuilt | **No** |
| Git tag, GitHub Release, or push performed | **No** |

## Traceability

IR-109 (this review — organization-independent); ET-071 (Work Order, Execution Record, `evidence/et-071/**`, all treated as objects under review, unmodified by this review), commit `4a389a8fd16f1b471d7a51490ce1e2463a3c4b4b`; IR-108 (session-level supporting review, not organization-independent, unmodified, sealed); GOV-020 (unmodified, the source of the exact gap ET-071 closes, §7); IR-093 (unmodified, independent confirmation of that gap); RR-002 (unmodified, RB-7 row / Section E); IR-107 (unmodified, most recent independent RB-7 re-confirmation prior to ET-071); IR-058 (unmodified, RB-7 origin definition, §23); ADR-0008, RCR-001 (unmodified, runtime-closure governing scope); ADR-0012, RCR-007 (unmodified, packaging-time governing scope); ET-034, ET-038 (Closed, unmodified); IR-029, IR-033 (unmodified, sealed); ET-066 (halted, unmodified, preserved as Stop Condition precedent); ET-066-R1, ET-067 (Closed, unmodified); IR-089, IR-090, IR-091, IR-092 (unmodified, sealed); Requirements Catalog and Traceability Matrix (independently confirmed byte-unchanged, §15); RB-7 (**explicitly Standing, not discharged, narrowed, or reinterpreted by this review** — now eligible for a future GOV cycle's own disposition decision, per §21); future RB-7 GOV reconciliation (**not started, not scoped, not performed here**).
