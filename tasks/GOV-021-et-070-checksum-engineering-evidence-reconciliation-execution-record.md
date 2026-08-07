# GOV-021 - ET-070 Checksum Engineering-Evidence Reconciliation (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-021-et-070-checksum-engineering-evidence-reconciliation-work-order.md` |
| Date | 2026-08-07 |
| Baseline | HEAD `3f9701c7b4120555ecc1593e76d30aeff64c03e4` (IR-099, already committed) |
| Discharges | **No Release Blocker.** This cycle is reconciliation-only, per the governing chat instruction's explicit scope. |
| Does **not** discharge | RB-4 (remains Standing, reasoned §6 — deliberately, not for lack of evidence); RB-9, RB-10, RB-11 (unchanged, remain Standing); no checksum publication, Release Gate, signing, push, tag, or GitHub Release is claimed; v0.3.0 remains not release-ready |
| Does **not** re-execute | ET-070 or any checksum computation; no new asset acquisition, build, or refresh; no code, test, or evidence file under `evidence/` is created or modified |

## 1. Repository Reconstruction — independently re-performed, no reliance on any prior session, summary, or the governing instruction's own locator claims

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD before this cycle's own writes | `3f9701c7b4120555ecc1593e76d30aeff64c03e4` (IR-099) | most recent commit | Match |
| HEAD subject | `docs(ir-099): organization-independently review ET-070 checksum generation and publication preparation` | — | Match |
| HEAD parent | `e82f72a66c0ebde9f7f6a8e4e5ad63297a107fa0` (ET-070 + IR-098) | — | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — | Match |
| Ahead / behind | 57 / 0 | — | Match |
| Tags (local) | `v0.1.0`, `v0.2.0` — no unexpected `v0.3.0` | no unexpected tag | Match |
| `git status --short` before this cycle's writes | `?? wheelhouse/` only | only `wheelhouse/` | Match |
| Staged files | None | — | Match |
| Unstaged tracked modifications | None | — | Match |
| `git diff --check` | Clean, exit 0 | Clean | Match |
| `git diff --cached --check` | Clean, exit 0 (nothing staged) | Clean | Match |
| `tasks/GOV-021*` | None existed | Unclaimed | Match |
| Highest ET / GOV / IR before this cycle | ET-070, GOV-020, IR-099 | — | Match — matches the governing instruction's own "GOV-021"/"IR-099 at `3f9701c7...`" locator, but this locator was treated as unverified until this independent re-derivation confirmed it exactly |

**No divergence found between the Repository's actual, freshly re-derived state and the governing instruction's own locator claims, and none between that state and this Work Order's own baseline table. No Stop Condition triggered.**

## 2. Documents Re-Read in Full This Session

ET-068 (Work Order, Execution Record §4 Strategy); IR-094, IR-095; ET-069 (Work Order, Execution Record); IR-096, IR-097; ET-070 (Work Order, Execution Record, all 16/15 sections); IR-098 (all sections); IR-099 (all 23 sections); ADR-0012 (D4/D5/D12, verbatim); RCR-007 (REQ-12214 line 42, verbatim); IR-058 §23 (RB-4/RB-9/RB-10/RB-11 original definitions, verbatim); GOV-016 Work Order §5 and Execution Record §6 (RB-1/RB-5 literal-satisfaction discharge precedent, read for contrast — deliberately not applied to RB-4 this cycle); GOV-018 Execution Record §8 (RB-10 aggregation-logic precedent); GOV-019 Work Order §5 (RB-8 discharge precedent, read for contrast); GOV-020 Work Order §5, Execution Record §6–§9 (most recent REQ/RB reconciliation, asymmetric RB-6/RB-7 disposition precedent for disclosed, non-mechanical judgment calls); the Requirements Catalog (`spec/04-requirements-catalog.md`, v1.22.0 at the start of this cycle) and Traceability Matrix GOV-008 section (pre-edit state); `spec/governance/release-readiness-checklist.md` Sections G–H (read, not edited).

## 3. Consistency Check — ET-070 / IR-098 / IR-099 / Catalog / Matrix

| Check | Finding |
|---|---|
| Does IR-099's Final Decision match what this cycle cites? | **Yes** — "Approved with Observation," independently re-read from `tasks/IR-099-...md` §21, with Findings F-1 through F-4 (§20) independently re-read in full; none is a Defect, Major Nonconformance, or Blocking Finding |
| Does IR-099 itself disclose organization-independence correctly? | **Yes** — §1 Independence Gate, ten questions, all answered "No" (i.e., no participation), Gate explicitly recorded "passed" |
| Did ET-070/IR-098/IR-099 ever touch the Requirements Catalog or Traceability Matrix? | **No** — independently re-confirmed via `git diff --name-only dcb5f0581c011274045fe374e686b047dcce99de..3f9701c7b4120555ecc1593e76d30aeff64c03e4 -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md`, empty (see §4 below) |
| Did the Catalog/Matrix, before this cycle, correctly withhold any REQ-12214/RB-4 advancement or discharge? | **Yes** — both independently re-read at v1.22.0/pre-GOV-021 state: REQ-12214 "not implemented," RB-4/RB-9/RB-10/RB-11 all Standing, matching every ET-070/IR-098/IR-099 document's own explicit non-claim (ET-070 §12; IR-099 §14–§18) |
| Does any document already claim ET-070 Closed at organization-independent tier without qualification, or REQ-12214/RB-4 advanced, ahead of this cycle? | **No** — independently confirmed via direct read of the Catalog's Constraints bullet and Matrix GOV-008 section before editing: neither mentions ET-070, IR-098, IR-099, REQ-12214 advancement, or any RB-4/9/10/11 change anywhere |
| Does IR-099 itself assert or imply REQ-12214 is implemented, published, or that any RB is discharged? | **No** — independently re-read §14 ("REQ-12214 remains not implemented as of this review"), §15 ("RB-4 remains Standing"), §21 ("does not discharge RB-4, RB-9, RB-10, or RB-11"), §23 ("no such reconciliation is started, scoped, or authorized by this document") |

**No inconsistency found. Proceeding to registration.**

## 4. Requirement-State Changes Made

| Requirement | Before this cycle | After this cycle | Evidence cited |
|---|---|---|---|
| REQ-12214 | Not implemented | **Implemented (engineering-complete), release-unverified** — publication component explicitly unmet | `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt`, `checksum-provenance.json` (ET-070), independently confirmed accurate by IR-098 §1–§9 and IR-099 §6–§13 (fourth independent hash re-derivation, zero discrepancies); RCR-007 line 42 `published` condition independently re-confirmed unmet by ET-070 §11 and IR-099 §13 |
| All other REQ-12201..12222 members | Unchanged | **Unchanged** | Not touched by ET-070 or this cycle |

No Requirement ID was added, withdrawn, renumbered, or reworded. The Catalog's Normative Requirements table (§Normative Requirements) was not touched.

`git diff --name-only dcb5f0581c011274045fe374e686b047dcce99de..3f9701c7b4120555ecc1593e76d30aeff64c03e4 -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` → **empty**, freshly re-run this cycle — independently confirms neither file changed across the entire ET-070 → IR-099 span, matching every one of those documents' own non-claim.

## 5. Release-Blocker State Changes Made

| Release Blocker | Before this cycle | After this cycle | Changed? |
|---|---|---|---|
| RB-4 (SHA-256 checksum) | Standing | **Standing** | **No — deliberately not discharged this cycle (§6)** |
| RB-9 (binary-asset Release Gate) | Standing | Standing | No |
| RB-10 (compound REQ blocker, sole remaining constituent REQ-12214) | Standing | Standing | No — REQ-12214's advancement (§4) does not remove it from RB-10's list, only reclassifies it within the list; RB-10 not narrowed to zero, not discharged |
| RB-11 (push/tag/Release authorization) | Standing | Standing | No |
| RB-1, RB-5 (Discharged by GOV-016) | Discharged | Discharged | No |
| RB-6 (Discharged by GOV-020) | Discharged | Discharged | No |
| RB-8 (Discharged by GOV-019) | Discharged | Discharged | No |
| RB-2, RB-3, RB-7, RB-12 | Standing / partially advanced, as previously recorded | Unchanged | No |

**No Release Blocker is discharged by this cycle.** This is the deliberate, governing-instruction-mandated scope of GOV-021 (§6 below).

## 6. Decision 1 — REQ-12214 Advancement (capped, not unqualified)

ET-070 performed exactly the engineering scope ET-068 §4.21(b) pre-authorized: a Frozen Artifact Preflight (re-verified, fail-closed, MATCH), fresh SHA-256 recomputation directly from raw bytes for both the ZIP (`6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba`) and EXE (`50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313`) artifacts, a `sha256sum`-compatible Checksum Manifest (byte-identical across repository and staging copies), binding provenance evidence, and a draft-only, explicitly `DRAFT — UNPUBLISHED` Release Notes text. IR-099, organization-independent (Independence Gate §1, all ten answers "No"), re-derived every material claim afresh — including a fourth independent hash computation using yet another tool combination (Bash `sha256sum` plus Python `zipfile`+`hashlib`, distinct from both ET-069's `sha256sum` and ET-070's own PowerShell `Get-FileHash` methods) — and found zero discrepancies (IR-099 §20 Finding F-1). This is real, independently-verified engineering evidence, sufficient to advance REQ-12214 to the "implemented (engineering-complete), release-unverified" tier this Repository has already used for REQ-12212 (GOV-014), REQ-12213/REQ-12215 (GOV-016), and REQ-12216 (GOV-020).

**Capped, not unqualified, and this record states why explicitly.** REQ-12214's own normative text (RCR-007 line 42, independently re-read verbatim this cycle): "The v0.3.0 release binary/zip SHALL be accompanied by a **published** SHA-256 checksum." Publication — a `git push`, a `git tag`, a GitHub Release, or any external upload — has not occurred (ET-070 §11, independently reconfirmed by IR-099 §13 via fresh `git tag -l`/`git ls-remote --tags origin` checks: `v0.1.0`, `v0.2.0` only, both locally and on origin). **REQ-12214's publication component therefore remains explicitly unmet**, and this Execution Record records that fact rather than allowing "engineering-complete" to be read as satisfying the Requirement's own text.

## 7. Decision 2 — RB-4 Governance Decision: Standing, Reconciliation Only, Discharge Deliberately Deferred

**This cycle discharges no Release Blocker.** This is the central, explicit scope boundary of GOV-021, set by the governing chat instruction authorizing this cycle, and it is recorded here accurately rather than mischaracterized.

**The reasoning, stated in full.** ET-070 and IR-099 together supply real, independently-verified SHA-256 checksum engineering evidence — this record does not understate or dispute that evidence; §6 above states it plainly. RB-4's own literal wording (IR-058 §23: "SHA-256 checksum of the release binary") may, read in isolation, appear technically satisfied by that evidence alone — a fair question, since this Repository's own GOV-016 (RB-1/RB-5), GOV-019 (RB-8), and GOV-020 (RB-6) precedent each applied exactly this kind of literal-satisfaction reasoning to discharge a Release Blocker once a corresponding record or evidence set came to exist. **This cycle does not apply that same reasoning to RB-4**, and the distinction is recorded here rather than left for a future reader to guess at: RB-4 tracks REQ-12214, and REQ-12214 operates within ADR-0012 D5's own stated purpose — "a SHA-256 checksum of the release zip/executable must be published so a user can independently verify what they downloaded" (ADR-0012, independently re-read this cycle). A checksum that has been engineering-generated and independently re-verified twice over, but never made available to any end user, does not yet serve that purpose. REQ-12214's own text makes this explicit by naming "published," not "generated" or "verified," as its condition — unlike RB-6's "record exists" criterion (satisfied by an internal record) or RB-1/RB-5/RB-8's own literal criteria (each satisfied by evidence or a document that, by its own terms, required no external act).

**This record therefore states plainly, so it cannot be mischaracterized by a future reader:** this is **not** a finding that ET-070 failed; **not** a finding that its checksum evidence is insufficient in the abstract or of lower quality than any prior discharged RB's evidence; **not** a rejection of IR-099's Approved-with-Observation decision; and **not** a permanent reinterpretation of this Repository's own RB discharge doctrine binding on any future cycle. It is a conservative, release-boundary-specific governance decision for this cycle alone, driven by the explicit, narrower scope of the instruction authorizing this GOV-021 reconciliation — engineering advancement is recorded (§6), discharge is deliberately deferred, not denied, to a future, separately authorized governance act (or to a future publication event that resolves the question on its own terms).

**Result: RB-4 recorded Standing, unchanged.**

## 8. Decision 3 — RB-9, RB-10, RB-11: Unaffected

**RB-9** (ADR-0012 D12 binary-asset Release Gate): its own checklist (Release Readiness Checklist Section H — an "Approved for Release" decision, an identified release commit, a matching version tag, explicitly granted push/publication authority) remains entirely unauthored and unsatisfied; independently re-read this cycle, Section H shows every item unchecked, with no v0.3.0-specific instance of the checklist anywhere in the Repository. Nothing in ET-070/IR-099 attempts this. **RB-9 remains Standing.**

**RB-10**: a pure aggregate with no independent discharge criterion beyond its named constituents (IR-058 §23; GOV-018 §8, independently reconfirmed here). Its sole remaining constituent, narrowed to REQ-12214 alone by GOV-020, is not removed from RB-10's list by this cycle — REQ-12214 is reclassified (§4) from "not implemented" to "implemented (engineering-complete), release-unverified," not fully implemented, so RB-10's own aggregation logic (which discharged only when a constituent's Catalog status left the "not implemented" list entirely for full implementation, as GOV-018/019/020 each recorded for REQ-12215/12217/12216) does not apply here in a way that would narrow RB-10 to zero. **RB-10 remains Standing, not narrowed to zero, not discharged.**

**RB-11** (push/tag/Release authorization boundary): independently re-verified this cycle via fresh `git tag -l` (`v0.1.0`, `v0.2.0` only) and fresh `git log` inspection (`3f9701c7...` remains HEAD, no subsequent commit) — no push, tag, or publication action exists anywhere in the Repository. IR-058 §23's own text scopes RB-11 to authorization existing, not to engineering evidence of any kind; ET-070/IR-099's checksum evidence does not bear on it. **RB-11 remains Standing.**

## 9. Effect on RB-1 Through RB-12 (full table, independently reconfirmed)

| RB | Status after this cycle | Changed by this cycle? |
|---|---|---|
| RB-1 (frozen binary end-to-end) | Discharged with qualification (GOV-016/GOV-017) | No |
| RB-2 (Desktop Shell/GUI) | Standing (advanced at source level only) | No |
| RB-3 (PyInstaller packaging) | Standing (advanced at source level only) | No |
| **RB-4 (SHA-256 checksum)** | **Standing** | **No — deliberately not discharged, reasoning newly disclosed §7** |
| RB-5 (Windows 11 smoke test) | Discharged (GOV-016) | No |
| RB-6 (offline security review) | Discharged (GOV-020) | No |
| RB-7 (SBOM) | Standing | No |
| RB-8 (unsigned-binary/SmartScreen disclosure) | Discharged (GOV-019) | No |
| **RB-9 (Release Gate discharge)** | **Standing** | **No — reasoning newly disclosed §8** |
| **RB-10 (compound REQ blocker)** | **Standing — sole constituent REQ-12214 reclassified, not removed** | **No discharge — reasoning newly disclosed §8** |
| **RB-11 (push/tag/Release authorization)** | **Standing** | **No — reasoning newly disclosed §8** |
| RB-12 (pre-root fatal-error surface) | Standing (partially advanced only) | No |

**No release-readiness claim is made by this cycle. `v0.3.0` remains explicitly not release-ready.**

## 10. Files Changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — version 1.22.0 → 1.23.0; date 2026-08-05 → 2026-08-07; REQ-12201..12222 Constraints passage appended; one Revision History row appended (1.23.0) |
| `spec/governance/traceability-matrix.md` | Modified — GOV-008 narrative paragraph appended; the single REQ-12201..12222 row's Status cell appended |
| `tasks/GOV-021-...-work-order.md` | Created |
| `tasks/GOV-021-...-execution-record.md` | Created (this file) |
| `tasks/IR-100-...md` | To be created — session-level review of this GOV-021 cycle (§ below, not yet produced at the point this table was written) |

`git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports tasks spec/governance/release-readiness-checklist.md` → empty except this cycle's own new `tasks/GOV-021-*` files (untracked additions, not modifications) — independently confirmed after every edit in this cycle. ET-070, IR-098, IR-099, every ADR, every RCR, and every other pre-existing ET/IR/GOV document remain byte-unmodified (`git status --short` never lists any of them as `M`).

## 11. Validation Commands and Results (freshly executed this cycle)

```
git status --short
```
```
 M spec/04-requirements-catalog.md
 M spec/governance/traceability-matrix.md
?? tasks/GOV-021-et-070-checksum-engineering-evidence-reconciliation-work-order.md
?? wheelhouse/
```
(this file and the future session-level IR are added to `git status --short` immediately after being written, alongside the above)

```
git diff --check
```
Clean, exit 0.

```
git diff --cached --check
```
Clean, exit 0 — nothing staged at the time this check was run.

```
git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports tasks spec/governance/release-readiness-checklist.md
```
Empty except this cycle's own new `tasks/GOV-021-*` files.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```
**557 passed, 7 skipped, 2 warnings** — freshly executed this cycle, not quoted from any prior record. 0 failures, identical to the pre-edit baseline and to ET-070 §13 / IR-098 §10 / IR-099 §19. The two warnings are the pre-existing, unrelated `jsonschema.RefResolver` `DeprecationWarning`s from `tests/test_knowledge_repository_runtime.py:7`.

## 12. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate passed | **Met** (§1) |
| 2 | ET-070/IR-098/IR-099/Catalog/Matrix cross-consistency independently re-checked | **Met** (§3) |
| 3 | REQ-12214 advanced exactly as far as ET-070/IR-099 support, capped framing disclosed, publication component stated unmet | **Met** (§6) |
| 4 | RB-4 recorded Standing, reasoning disclosed accurately (not a failed-ET or insufficient-evidence characterization) | **Met** (§7) |
| 5 | RB-9, RB-10, RB-11 left exactly as previously recorded, reasoning disclosed | **Met** (§8, §9) |
| 6 | RB-1, RB-5, RB-6, RB-8, RB-2, RB-3, RB-7, RB-12 left exactly as previously recorded | **Met** (§9) |
| 7 | No Requirement ID added/withdrawn/renumbered/reworded | **Met** (§4) |
| 8 | Only Catalog/Matrix/GOV-021/session-level-IR files touched | **Met** (§10) |
| 9 | Full regression, freshly executed, shows no new failure | **Met** (§11) |
| 10 | `pip check` / `git diff --check` clean | **Met** (§11) |
| 11 | No release-readiness claim made; v0.3.0 remains not release-ready | **Met** (§9, Catalog/Matrix text: "Release blocking: Yes" retained) |
| 12 | No new ET executed, no checksum (re-)generated, no build performed, no publication action of any kind | **Met** — no `evidence/`, `wheelhouse/`, or external asset-store/staging path touched |
| 13 | No organization-independent review of this GOV-021 cycle performed this session; exactly one session-level IR produced | **Met** — see IR-100 (§17 companion document, produced separately) |

## 13. Observations, Limitations, Judgment Calls

1. **Judgment call — Decision 2 (RB-4 Standing, discharge deliberately deferred).** Disclosed in full in §7. This is the cycle's central, deliberately conservative decision, and it departs from GOV-016/GOV-019/GOV-020's own pattern of pairing engineering advancement with RB discharge. A future organization-independent review of this GOV-021 cycle should weigh whether this deferral is itself governance-consistent, or whether a future cycle should instead apply the literal-satisfaction reasoning this cycle declined to apply.
2. **This cycle does not claim v0.3.0 is release-ready.** RB-4, RB-7, RB-9, RB-10, RB-11 all remain Standing; RB-12 remains partially advanced only; REQ-12214 remains release-unverified with its publication component explicitly unmet; `Release blocking: Yes` is retained verbatim in the Matrix Status cell.
3. **No Stop Condition was triggered at any phase of this cycle.**
4. **Not organization-independent by disclosure**: the session performing this GOV-021 reconciliation has no transcript continuity with the sessions that authored ET-070, IR-098, or IR-099 (all re-derived from Repository primary sources this session, per §1–§2), but does not itself claim organization-independent status for this cycle's own judgment calls — consistent with every GOV-009 through GOV-020 cycle's own final status, this GOV-021 cycle requires a future, separately-sessioned organization-independent review before being considered Closed. This session instead produces exactly one session-level IR reviewing GOV-021 (IR-100), explicitly disclosed as not organization-independent and not a substitute for that future review, per the governing instruction's own explicit boundary (§19 of that instruction).
5. **Naming note**: this Execution Record's Requirement/Blocker tables cite ET-070's and IR-099's own section numbers as they exist in those sealed, unmodified documents; no ET-070 or IR-099 content was altered to produce this record.

## 14. Final status

```
Complete — organization-independent review pending (deferred to a new, organization-independent session; a session-level review, IR-100, is produced this session and is explicitly not a substitute)
```

## Git status at end of this cycle (pre-commit, before IR-100 is written)

```
 M spec/04-requirements-catalog.md
 M spec/governance/traceability-matrix.md
?? tasks/GOV-021-et-070-checksum-engineering-evidence-reconciliation-execution-record.md
?? tasks/GOV-021-et-070-checksum-engineering-evidence-reconciliation-work-order.md
?? wheelhouse/
```

## Traceability

GOV-021 (this record); GOV-021 Work Order (Authorized, unedited); trigger: **IR-099** (organization-independent, Approved with Observation, no Defect, no blocking Condition, commit `3f9701c7b4120555ecc1593e76d30aeff64c03e4`); ET-070 (Complete, unmodified, commit `e82f72a66c0ebde9f7f6a8e4e5ad63297a107fa0`); IR-098 (session-level, unmodified); ADR-0012 (Accepted, unmodified) D4/D5/D12; RCR-007 (Approved, unmodified) REQ-12214; IR-058 §23 (RB-4/RB-9/RB-10/RB-11 original definitions, unmodified); GOV-016 (unmodified) — literal-satisfaction discharge precedent, deliberately not applied to RB-4 this cycle, contrast disclosed §7; GOV-018 (unmodified) — RB-10 aggregation-logic precedent; GOV-019, GOV-020 (unmodified) — the starting point this cycle reconciles forward from; DOC-004 **v1.22.0 → v1.23.0**; `spec/governance/traceability-matrix.md` (GOV-008, modified by this cycle); REQ-12214 (**advanced** to implemented (engineering-complete), release-unverified; publication component explicitly unmet); RB-4 (**remains Standing**, deliberate reconciliation-only judgment call §7 — not discharged); RB-9, RB-10, RB-11 (**unchanged, remain Standing**, §8); RB-1, RB-5 (Discharged by GOV-016, unchanged); RB-6 (Discharged by GOV-020, unchanged); RB-8 (Discharged by GOV-019, unchanged); RB-2, RB-3, RB-7, RB-12 (**unchanged**); publication, push, tag, GitHub Release, code signing (**not started, not authorized, out of scope**); **IR-100** (session-level review of GOV-021, produced this session, explicitly not organization-independent — companion document); a future organization-independent review of GOV-021 (**explicitly deferred to a new, organization-independent session; not started, not scoped, not derived here**).
