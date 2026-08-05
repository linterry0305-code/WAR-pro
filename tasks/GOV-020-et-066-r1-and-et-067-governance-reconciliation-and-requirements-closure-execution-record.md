# GOV-020 - ET-066-R1 and ET-067 Governance Reconciliation and Requirements Closure (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-020-et-066-r1-and-et-067-governance-reconciliation-and-requirements-closure-work-order.md` |
| Date | 2026-08-05 |
| Baseline | HEAD `5ef47afc1cc5d507737e8c663cb073495255a1f7` (IR-092, already committed) |
| Discharges | The Catalog/Matrix registration gap left open after ET-066/IR-088, ET-067/IR-089/IR-090, and ET-066-R1/IR-091/IR-092 (none of which touched `spec/04-requirements-catalog.md` or `spec/governance/traceability-matrix.md`) |
| Does **not** discharge | RB-7 (remains Standing, reasoned §6); RB-1..RB-5, RB-8, RB-9, RB-11, RB-12 (unchanged); REQ-12214 (remains not implemented); no checksum, Release Gate, signing, or release action is claimed; v0.3.0 remains not release-ready |
| Does **not** re-execute | ET-066-R1 or any scan; no new asset acquisition or refresh; no code, test, or evidence file is created or modified |

## 1. Repository Reconstruction — independently re-performed, no reliance on any prior session or summary

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD before this cycle's own writes | `5ef47afc1cc5d507737e8c663cb073495255a1f7` (IR-092) | most recent commit | Match |
| HEAD subject | `docs(ir-092): independently review ET-066-R1 security evidence` | — | Match |
| HEAD parent | `a9a3172657c61f81e50f46afa9c64c58a1bb128f` (ET-066-R1 + IR-091) | — | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — | Match |
| Ahead / behind | 49 / 0 | — | Match |
| Tags | `v0.1.0`, `v0.2.0` — no unexpected tag | no unexpected tag | Match |
| `git status --short` before this cycle's writes | `?? wheelhouse/` only | only `wheelhouse/` | Match |
| Staged files | None | — | Match |
| Unstaged tracked modifications | None | — | Match |
| `git diff --check` | Clean, exit 0 | Clean | Match |
| `git diff --cached --check` | Clean, exit 0 (nothing staged) | Clean | Match |
| `tasks/GOV-020*` | None existed | Unclaimed | Match |
| Highest ET / GOV / IR before this cycle | ET-067 (and ET-066-R1), GOV-019, IR-092 | — | Match |

**No divergence found between the Repository's actual, freshly re-derived state and this Work Order's own baseline table. No Stop Condition triggered.**

## 2. Documents Re-Read in Full This Session

ET-066 Work Order and Execution Record; IR-088; ET-067 Work Order and Execution Record; IR-089; IR-090; ET-066-R1 Execution Record; IR-091; IR-092 (all 11 sections); GOV-019 Execution Record; GOV-018 Execution Record (RB-10 aggregation-logic precedent, §8); GOV-017 Execution Record (ratification-form precedent for a disclosed procedural Minor Nonconformance); IR-058 §23 (RB-1..RB-11 original definitions, verbatim); ADR-0012 (D5 and Consequences/Phase K sequence); RCR-007 (REQ-12216 line 44, verbatim); ET-033, ET-034 (`requirements-et026.sbom.json` provenance), ET-037 (SBOM evidence-integrity finding), ET-038 (SBOM repair, Closed, IR-033 approved); the current Requirements Catalog (`spec/04-requirements-catalog.md`, v1.21.0 at the start of this cycle) and Traceability Matrix GOV-008 section (pre-edit state).

## 3. Consistency Check — ET-066 / IR-088 / ET-067 / IR-089 / IR-090 / ET-066-R1 / IR-091 / IR-092 / Catalog / Matrix

| Check | Finding |
|---|---|
| Does IR-090's Final Status match what this cycle cites? | **Yes** — ET-067 "Approved as the governing Security Asset Lifecycle Strategy," independently re-read from `tasks/IR-090-...md` §17 |
| Does IR-092's Final Review Decision match what this cycle cites? | **Yes** — "Approved with Observation," independently re-read from `tasks/IR-092-...md` §11, with the sole finding (§8.7, Minor Nonconformance) independently re-read in full |
| Do IR-090/IR-092 themselves disclose organization-independence correctly? | **Yes** — IR-090 §1 (Independence Gate, six questions, all "No"/"not known from memory"); IR-092 header ("Every substantive claim below was independently re-derived...", "Fresh-session discipline") |
| Did ET-066/ET-067/ET-066-R1 ever touch the Requirements Catalog or Traceability Matrix? | **No** — independently re-confirmed via `git diff --name-only 9d6dd9cf71b63bd033131ce73e207433bddf6de1..5ef47afc1cc5d507737e8c663cb073495255a1f7 -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md`, empty (see §4 below) |
| Did the Catalog/Matrix, before this cycle, correctly withhold any REQ-12216/RB-6/RB-7/RB-10 advancement? | **Yes** — both independently re-read at v1.21.0/pre-GOV-020 state: REQ-12216 "not implemented," RB-6/RB-7 Standing, RB-10 narrowed to REQ-12214/REQ-12216 by GOV-019, matching every ET-066/-R1/ET-067 document's own explicit non-claim |
| Does any document already claim ET-066-R1 Closed at organization-independent tier without qualification, or REQ-12216/RB-6 advanced, ahead of this cycle? | **No** — independently confirmed via direct read of the Constraints bullet and Matrix GOV-008 section before editing: neither mentions ET-066, ET-067, ET-066-R1, IR-088 through IR-092, REQ-12216 advancement, RB-6 discharge, or RB-7/RB-10 changes anywhere |

**No inconsistency found. Proceeding to registration.**

## 4. Requirement-State Changes Made

| Requirement | Before this cycle | After this cycle | Evidence cited |
|---|---|---|---|
| REQ-12216 | Not implemented | **Implemented (engineering-complete), release-unverified** | `evidence/et-066-r1/packaging-time-dependencies.sbom.json`, `packaging-time-dependencies.grype.json` (ET-066-R1), independently confirmed accurate by IR-091 §2–§8 and IR-092 §2–§7; ET-067 §4.6 Reuse Authorization (organization-independently approved, IR-090); compound-text reading resolved via ADR-0012 D5 (disclosed judgment call, §6 below) |
| REQ-12214 | Not implemented | **Unchanged** | Not touched, not claimed, no new evidence produced |
| All other REQ-12201..12222 members | Unchanged | **Unchanged** | Not touched by ET-066/ET-067/ET-066-R1 or this cycle |

No Requirement ID was added, withdrawn, renumbered, or reworded. The Catalog's Normative Requirements table (§Normative Requirements) was not touched.

`git diff --name-only 9d6dd9cf71b63bd033131ce73e207433bddf6de1..5ef47afc1cc5d507737e8c663cb073495255a1f7 -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` → **empty**, freshly re-run this cycle — independently confirms neither file changed across the entire ET-066 → IR-092 span, matching every one of those documents' own non-claim.

## 5. Decision 1 — REQ-12216 Advancement (disclosed interpretive judgment call)

**Applied exactly the reasoning disclosed in the Work Order §5.** REQ-12216's own text is compound in surface form ("the v0.3.0 release binary **and** any newly introduced packaging-time dependency SHALL complete an offline security/dependency review"). No document anywhere in this Repository — not RCR-007, not ADR-0012, not any ET from ET-031 through ET-067 — has ever defined or performed a scan of the compiled binary's own bytes (malware/heuristic scanning of the `.exe`); every offline security/dependency scan ever executed here (ET-032/033/034/037/038 for the eight-package runtime closure; ET-066/066-R1 for the seven-package packaging-time closure) is a dependency-manifest-and-SBOM scan. ADR-0012 D5 — REQ-12216's own direct architectural origin — states the obligation as "an offline security/dependency scan of **the new packaging-time dependencies**," naming only the dependency-level activity, not a separate binary-content scan. Reading REQ-12216's compound clause through its own controlling architectural gloss resolves it to one obligation, now evidenced by ET-066-R1's real, hash-bound SBOM and Grype scan (`matches: []`), produced under ET-067 §4.6's organization-independently-approved Reuse Authorization and independently re-verified accurate by IR-092 §§2–7 (asset identity, evidence-file hashes, SBOM/scan content, regression, completion language, and the §4.6 mechanism itself).

**Framing capped, not unqualified.** "Implemented (engineering-complete), release-unverified" — not plain "implemented" — because (a) the scan relied on a reused, calendar-aged database (~312.83h, measured against a 120h default) under a disclosed, bounded override (`GRYPE_DB_MAX_ALLOWED_BUILT_AGE=336h`), not a freshly acquired one, and (b) no release, tag, or GitHub Release has occurred. This mirrors exactly how GOV-014 capped REQ-12212 and GOV-016 capped REQ-12213/REQ-12215.

**Disclosed, not resolved unilaterally**: this is this cycle's own reasoned interpretation of a genuinely compound requirement text, flagged here and in the Work Order §5, so a future organization-independent review of this GOV-020 cycle (IR-093) can weigh and, if it disagrees, correct it.

## 6. Decision 2 — RB-6 Literal-Satisfaction Discharge

IR-058 §23 defines RB-6's Standing criterion as exactly "no record exists." A record now exists: ET-066-R1's Execution Record and nine evidence files, reviewed session-level by IR-091 and organization-independently by IR-092 (Approved with Observation — the sole finding a content-neutral procedural Minor Nonconformance unrelated to the review's own substantive engineering conclusions). This is the same literal-satisfaction pattern GOV-016 applied to RB-1/RB-5 and GOV-019 applied to RB-8.

**Qualification written into this record, not left implicit** (mirroring GOV-017's RB-1 qualification): this discharge covers dependency-level offline security-review evidence for **both** closures that exist in this Repository — the eight-package runtime closure (ADR-0008/RCR-001, ET-033/034/038) and the seven-package packaging-time closure (ADR-0012, ET-062/066/066-R1) — under the reuse/refresh discipline ET-067 now formally governs. It does **not** cover, and must not be read as covering, a scan of the compiled binary's own bytes (Decision 1's own finding: no such obligation has ever been defined anywhere in this Repository), and it does **not** itself constitute or authorize a Release Gate discharge (RB-9, untouched, standing).

**Result: RB-6 recorded Discharged.**

## 7. Decision 3 — RB-7 (SBOM) Insufficiency — Standing Maintained, Not Blurred

**The question, and the answer stated plainly first: a packaging-time-only SBOM does not satisfy RB-7. RB-7 remains Standing.**

**Reasoning.** IR-058 §23 defines RB-7's Standing criterion as "no artifact exists," recorded 2026-07-30 — after RCR-007/ADR-0012 (2026-07-28) already existed. At that time, a real SBOM artifact for the eight-package runtime closure already existed in this Repository (`requirements-et026.sbom.json`, produced by ET-034, repaired by ET-038, IR-032/IR-033 approved) — and IR-058's own author, with the opportunity to treat that pre-existing artifact as satisfying RB-7, did not: RB-7 was still recorded "Standing — no artifact exists." This is this Repository's own contemporaneous, considered position that RB-7 requires SBOM coverage of the v0.3.0 release's *own* dependency surface, not merely a pre-existing, differently-governed v0.2.0-era artifact produced under a distinct requirement basis (RCR-001/ADR-0008). Independently re-confirmed: no GOV cycle from GOV-009 through GOV-019 ever cited the ET-034/ET-038 SBOM as RB-7 evidence, despite each having the opportunity to.

ET-066-R1's `packaging-time-dependencies.sbom.json` now supplies real, hash-verified SBOM coverage for the seven-package packaging-time closure — one of the two dependency closures the v0.3.0 binary ships. Even setting aside whether the ET-034/ET-038 artifact remains currently valid (a question this cycle does not itself re-verify — no file under `evidence/` or `wheelhouse/` is touched, per the Authorized File Boundary), no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement, and this cycle does not manufacture that reconciliation retroactively out of two artifacts that were never brought into the same chain of custody by any prior document. A Release Blocker literally named "SBOM" is not satisfied by a demonstrably partial artifact.

**Disclosed judgment call, symmetric with Decision 2's discharge**: the same kind of literal-reading discipline that supports RB-6's discharge (a record now exists, matching its literal criterion) here supports RB-7's continued standing (an artifact covering the *whole* release does not yet exist, and RB-7's own text is not qualified to "packaging-time" the way RB-6's "record" was general enough to be satisfied by either closure's evidence). **RB-7 remains Standing — not a partial credit, not a "substantially discharged" framing.**

## 8. Decision 4 — RB-10 Narrowing

RB-10 is a pure aggregate with no independent discharge criterion beyond its named constituents (IR-058 §23; GOV-018 §8, independently reconfirmed here by direct re-read). REQ-12216's advancement (§5 above) removes it from RB-10's remaining-constituent list by the same mechanical consequence GOV-018 applied when REQ-12215 advanced and GOV-019 applied when REQ-12217 advanced. RB-10's sole remaining constituent is **REQ-12214** (SHA-256 checksum publication) — untouched by ET-066/ET-066-R1/ET-067 and independently reconfirmed not implemented (no checksum published anywhere in the Repository, re-checked this cycle).

**Result: RB-10 narrowed to REQ-12214 only. RB-10 itself remains Standing.**

## 9. Decision 5 — IR-092 Minor Nonconformance Ratification

IR-092 §8.6–§8.7 already independently derived — not merely accepted from ET-066-R1's own framing — that the total absence of any `ET-066-R1-*-work-order.md` document is a **Minor Nonconformance**: content-neutral (does not disturb any engineering claim, all independently re-verified accurate by IR-092 §§1–7), but exceeding a mere Observation (it breaks an unbroken, cross-referenced, 100%-consistent prior practice — every ET in this Repository's history, including ET-066 itself, produced a physical Work Order, even when a chat instruction was the authorization source). IR-092 additionally found the deviation only **partially** disclosed — surfaced to the Product Owner in-session, but never written into the committed ET-066-R1 Execution Record itself. IR-092 recommended, but did not require, either (a) a retroactive Work Order or (b) explicit ratification "mirroring GOV-017's ratification of the IR-079 commit deviation."

**This cycle selects ratification (option (b))**, for the same reason GOV-017 chose ratification over rewrite for the IR-079 deviation: retroactively authoring a Work Order for already-executed work would misrepresent the document's own nature (a Work Order precedes and authorizes; it does not follow and describe), whereas a dated, honest ratification record preserves the historical fact without fabricating a document's timeline.

**Ratification recorded**: IR-092 §8.7's finding is formally acknowledged as a disclosed, content-neutral, non-blocking historical fact. It is not reversed. No `reset`, `rebase`, `amend`, or history rewrite is performed or recommended — ET-066-R1's own commit (`a9a3172657c61f81e50f46afa9c64c58a1bb128f`) remains exactly as originally created. **This ratification is event-specific and explicitly non-precedential**: it applies to ET-066-R1 alone and must not be read as licensing any future ET, including one authorized by chat instruction or exercising ET-067 §4.6's reuse mechanism, to omit a physical Work Order document.

## 10. Effect on RB-1 Through RB-12 (full table, independently reconfirmed)

| RB | Status after this cycle | Changed by this cycle? |
|---|---|---|
| RB-1 (frozen binary end-to-end) | Discharged with qualification (GOV-016/GOV-017) | No |
| RB-2 (Desktop Shell/GUI) | Standing (advanced at source level only) | No |
| RB-3 (PyInstaller packaging) | Standing (advanced at source level only) | No |
| RB-4 (SHA-256 checksum) | Standing | No |
| RB-5 (Windows 11 smoke test) | Discharged (GOV-016) | No |
| **RB-6 (offline security review)** | **Discharged** | **Yes — §6** |
| **RB-7 (SBOM)** | **Standing** (independently re-confirmed, not merely carried forward) | **Reasoning newly disclosed, status unchanged — §7** |
| RB-8 (unsigned-binary/SmartScreen disclosure) | Discharged (GOV-019) | No |
| RB-9 (Release Gate discharge) | Standing | No |
| **RB-10 (compound REQ blocker)** | **Standing — narrowed to REQ-12214 only** | **Yes — §8** |
| RB-11 (push/tag/Release authorization) | Standing | No |
| RB-12 (pre-root fatal-error surface) | Standing (partially advanced only) | No |

**No release-readiness claim is made by this cycle. `v0.3.0` remains explicitly not release-ready.**

## 11. Files Changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — version 1.21.0 → 1.22.0; date 2026-08-04 → 2026-08-05; REQ-12201..12222 Constraints passage appended; one Revision History row appended (1.22.0) |
| `spec/governance/traceability-matrix.md` | Modified — GOV-008 narrative paragraph appended; the single REQ-12201..12222 row's Status cell appended |
| `tasks/GOV-020-...-work-order.md` | Created |
| `tasks/GOV-020-...-execution-record.md` | Created (this file) |

`git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports tasks` → empty except this cycle's own two new `tasks/GOV-020-*` files (untracked additions, not modifications) — independently confirmed after every edit in this cycle. ET-066, IR-088, ET-067, IR-089, IR-090, ET-066-R1, IR-091, IR-092, every ADR, every RCR, and every other pre-existing ET/IR/GOV document remain byte-unmodified (`git status --short` never lists any of them as `M`).

## 12. Validation Commands and Results (freshly executed this cycle)

```
git status --short
```
```
 M spec/04-requirements-catalog.md
 M spec/governance/traceability-matrix.md
?? tasks/GOV-020-et-066-r1-and-et-067-governance-reconciliation-and-requirements-closure-work-order.md
?? wheelhouse/
```
(this file itself is added to `git status --short` immediately after being written, alongside the above)

```
git diff --check
```
Clean, exit 0 (CRLF-normalization notices only, not errors).

```
git diff --cached --check
```
Clean, exit 0 — nothing staged at the time this check was run.

```
git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports tasks
```
Empty except this cycle's own two new `tasks/GOV-020-*` files.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```
**557 passed, 7 skipped, 2 warnings** — freshly executed this cycle both before and after the Catalog/Matrix edits, not quoted from any prior record. 0 failures, identical to the pre-edit baseline. The two warnings are the pre-existing, unrelated `jsonschema.RefResolver` `DeprecationWarning`s from `tests/test_knowledge_repository_runtime.py:7`.

## 13. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate passed | **Met** (§1) |
| 2 | ET-066/IR-088/ET-067/IR-089/IR-090/ET-066-R1/IR-091/IR-092/Catalog/Matrix cross-consistency independently re-checked | **Met** (§3) |
| 3 | REQ-12216 advanced exactly as far as IR-091/IR-092 support, framing disclosed as a judgment call | **Met** (§5) |
| 4 | REQ-12214 left untouched | **Met** (§4) |
| 5 | RB-6 discharge reasoning disclosed as a judgment call, qualified, not asserted silently | **Met** (§6) |
| 6 | RB-7 disposition disclosed as a judgment call, not left ambiguous, Standing maintained | **Met** (§7) |
| 7 | RB-1..RB-5, RB-8, RB-9, RB-11, RB-12 left exactly as previously recorded | **Met** (§10) |
| 8 | RB-10 narrowed to REQ-12214 only, not discharged | **Met** (§8, §10) |
| 9 | IR-092 §8.7 Minor Nonconformance ratified, non-precedentially, per GOV-017 precedent | **Met** (§9) |
| 10 | No Requirement ID added/withdrawn/renumbered/reworded | **Met** (§4) |
| 11 | Only Catalog/Matrix/GOV-020 files touched | **Met** (§11) |
| 12 | Full regression, freshly executed, shows no new failure | **Met** (§12) |
| 13 | `pip check` / `git diff --check` clean | **Met** (§12) |
| 14 | No release-readiness claim made; v0.3.0 remains not release-ready | **Met** (§10, Catalog/Matrix text: "Release blocking: Yes" retained) |
| 15 | No new ET executed, no scan re-run, no asset acquired or refreshed | **Met** — no `evidence/`, `wheelhouse/`, or external asset-store path touched |

## 14. Observations, Limitations, Judgment Calls

1. **Judgment call — Decision 1 (REQ-12216 compound-text reading via ADR-0012 D5).** Disclosed in full in §5. A future organization-independent review of this GOV-020 cycle should weigh this interpretation first, exactly as GOV-016's RB-1/RB-5 discharge and GOV-019's RB-8 discharge each invited equivalent scrutiny.
2. **Judgment call — Decision 2 (RB-6 discharge) and Decision 3 (RB-7 standing) are a matched pair, reasoned symmetrically but reaching opposite dispositions** — disclosed together in §6–§7 precisely so a future reviewer can check that the asymmetry (RB-6 discharged, RB-7 not) is principled (RB-6's "record exists" criterion is satisfied by either closure's evidence; RB-7's implicit "for the whole release" scope is not satisfied by one closure's SBOM alone) rather than inconsistent.
3. **This cycle does not claim v0.3.0 is release-ready.** RB-4, RB-7, RB-9, RB-10, RB-11 all remain standing; RB-12 remains partially advanced only; REQ-12214 remains not implemented; `Release blocking: Yes` is retained verbatim in the Matrix Status cell.
4. **No Stop Condition was triggered at any phase of this cycle.**
5. **Not organization-independent by disclosure**: the session performing this GOV-020 reconciliation has no transcript continuity with the sessions that authored ET-066, ET-067, or ET-066-R1 (per the governing instruction's own "rebuild all facts from the Repository, no reliance on any prior session" framing), but does not itself claim organization-independent status for this cycle's own judgment calls — consistent with every GOV-009 through GOV-019 cycle's own final status, this GOV-020 cycle requires a future, separately-sessioned organization-independent review (**IR-093**) before being considered Closed. Per the governing instruction, IR-093 is explicitly deferred to a new, organization-independent session and is **not** started, scoped, or derived here.

## 15. Final status

```
Complete — organization-independent review pending (IR-093, deferred to a new session)
```

## Git status at end of this cycle (pre-commit)

```
 M spec/04-requirements-catalog.md
 M spec/governance/traceability-matrix.md
?? tasks/GOV-020-et-066-r1-and-et-067-governance-reconciliation-and-requirements-closure-execution-record.md
?? tasks/GOV-020-et-066-r1-and-et-067-governance-reconciliation-and-requirements-closure-work-order.md
?? wheelhouse/
```

## Traceability

GOV-020 (this record); GOV-020 Work Order (Authorized, unedited); triggers: **IR-090** (organization-independent, Approved, no Defect, commit `63f662b01e62cf9e88003016c7d1bdde7aa6c1a3`), **IR-092** (organization-independent, Approved with Observation, no Defect, one disclosed Minor Nonconformance, commit `5ef47afc1cc5d507737e8c663cb073495255a1f7`); ET-066 (Stop Condition Triggered, not Closed, unmodified, commit `82774ae456a15b8d3162d8ef981845746dede7fa`); IR-088 (session-level, unmodified); ET-067 (Closed at organization-independent tier, unmodified, commit `63f662b01e62cf9e88003016c7d1bdde7aa6c1a3`); IR-089 (session-level, unmodified); ET-066-R1 (Complete, unmodified, commit `a9a3172657c61f81e50f46afa9c64c58a1bb128f`); IR-091 (session-level, unmodified); ADR-0012 (Accepted, unmodified) D5; RCR-007 (Approved, unmodified) REQ-12216; IR-058 §23 (RB-6/RB-7/RB-10 original definitions, unmodified); GOV-017 (unmodified) — ratification-form precedent for Decision 5; GOV-018 (unmodified) — RB-10 aggregation-logic precedent; GOV-019 (unmodified) — the starting point this cycle reconciles forward from; DOC-004 **v1.21.0 → v1.22.0**; `spec/governance/traceability-matrix.md` (GOV-008, modified by this cycle); REQ-12216 (**advanced** to implemented (engineering-complete), release-unverified); RB-6 (**Discharged**, judgment call §6); RB-7 (**remains Standing**, judgment call §7); RB-10 (**narrowed to REQ-12214 only, remains Standing**); IR-092 Minor Nonconformance (**ratified, non-precedential**, §9); RB-1, RB-5 (Discharged by GOV-016, unchanged); RB-8 (Discharged by GOV-019, unchanged); RB-2, RB-3, RB-4, RB-9, RB-11, RB-12 (**unchanged, standing**); Security scan of the compiled binary's own bytes, Release Candidate, checksum publication, code signing (**not started, not authorized, out of scope, and per Decision 1 not a defined obligation in this Repository**); **IR-093** (organization-independent review of GOV-020 — explicitly deferred to a new, organization-independent session per the governing instruction; not started, not scoped, not derived here).
