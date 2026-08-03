# GOV-018 - Reconcile RB-10 Requirement Membership and REQ-12215 Status Consistency (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-018-reconcile-rb-10-requirement-membership-and-req-12215-status-consistency-work-order.md` |
| Date | 2026-08-03 |
| Baseline | HEAD `fb15248d37655908cb611452261b7c06a8ddc51d` (IR-083) |
| Type | Documentation-only governance reconciliation |
| Does **not** discharge | Any Release Blocker other than a wording correction to RB-10's carried-forward membership description; RB-1..RB-4, RB-6..RB-12 all unchanged; RB-10 itself remains **Standing** |

## 1. Repository baseline — independently re-acquired

| Check | Observed |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (before this cycle's writes) | `fb15248d37655908cb611452261b7c06a8ddc51d` |
| HEAD subject | `docs(ir-083): independently review ET-064 remediation` |
| HEAD parent | `a28d8e2a46370c03a98abfa9ef0402b811ca7efb` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 38 / 0 |
| Tags | `v0.1.0`, `v0.2.0` — no unexpected tag |
| `git status --short` (before writes) | `?? wheelhouse/` only |
| Staged files | None |
| Unstaged tracked files | None |
| Untracked files | The 12 pre-existing `wheelhouse/*.whl` files only |
| `git diff --check` | Clean, exit 0 |

**No unsafely-attributable tracked modification found. No Stop Condition triggered.**

## 2. Contradiction reproduction

Independently re-read, this session:

- **RCR-007** (`tasks/RCR-007-windows-desktop-mvp-authorization.md`): REQ-12214 = published SHA-256 checksum; **REQ-12215 = Windows 11 smoke test (launch, run, exit)**; REQ-12216 = offline security/dependency review; REQ-12217 = unsigned-binary/SmartScreen disclosure.
- **IR-058** §23 (`tasks/IR-058-gov-010-independent-governance-closure-review.md`): RB-10's original definition — `RB-10 | REQ-12214..REQ-12217 not implemented | Standing`.
- **ET-063** Work Order / Execution Record: the Execution Record's own "Does not discharge" line already correctly narrows the range to **`REQ-12214/12216/12217`** (three items) when describing what remains outstanding after ET-063 — evidence that ET-063 itself did not touch REQ-12215's separate advancement, which was later performed by GOV-016.
- **IR-078**, **IR-079**: neither mentions RB-10 by name; both concern ET-063's frozen-binary smoke-test evidence (RB-1, RB-5).
- **GOV-016** Work Order / Execution Record: explicitly advances REQ-12215 "from 'not implemented' to implemented (engineering-complete), release-unverified" and records **RB-5 Discharged** — and, in the same Execution Record, the RB-10 table row states `RB-10 (REQ-12214..12217 not implemented) | Standing, unchanged | None of those four requirements was touched by ET-063 or this cycle`. This sentence is itself inaccurate on its own terms: REQ-12215 — one of the four named in that exact range — **was** touched and advanced by this same cycle, a few paragraphs earlier in the same document.
- **IR-080**: reviewed GOV-016 and confirmed, by its own stated method, that "RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12 were independently confirmed **byte-for-byte unchanged** in the Catalog/Matrix diff" — a diff-against-the-prior-commit check, not a self-consistency check of the surviving text against the newly-advanced REQ-12215 state recorded in the same commit.
- **GOV-017** Work Order / Execution Record: ratifies RB-1's discharge with qualification; explicitly states "RB-2 through RB-12 ... remain exactly as GOV-016 last recorded them" — i.e. GOV-017 knowingly carried the same RB-10 text forward unchanged, without re-examining it.
- **IR-081**: reviewed GOV-017; repeats `RB-10 (REQ-12214..12217 not implemented) | Standing | No` in its own unaffected-blocker table, again without flagging the range.

**Independently reproduced in the current, live document text (not from any prior summary):**

- `spec/04-requirements-catalog.md`, the REQ-12201..12222 Constraints bullet (pre-edit): after explicitly stating *"REQ-12215 (Windows 11 smoke test: launch, run, exit) is likewise advanced by **GOV-016** from 'not implemented' to **implemented (engineering-complete), release-unverified**..."*, the same continuous paragraph later states, unqualified: *"REQ-12214..12217 remain **not implemented**."*
- `spec/governance/traceability-matrix.md`, the GOV-008 narrative paragraph (line 403, pre-edit): the same pattern — *"REQ-12213/REQ-12215 are advanced from 'partially implemented'/'not implemented' to 'implemented (engineering-complete), release-unverified.'"* immediately followed, a clause later, by *"REQ-12212 remains exactly as GOV-014 left it; REQ-12214..12217 remain not implemented; ..."*
- `spec/governance/traceability-matrix.md`, the REQ-12201..12222 row's live Status cell (line 407, pre-edit): stated outright, *"No checksum, Windows 11 smoke test, offline security review, SBOM, unsigned-binary/SmartScreen disclosure, or v0.3.0 Release Gate exists"* — a direct factual claim that no Windows 11 smoke test exists, in the same cell that, a few sentences later, states *"**GOV-016** records **RB-1** ... and **RB-5** ('Windows 11 smoke test') as **Discharged**..."*

**Confirmed: the contradiction exists, is reproducible from primary, current-live document text (not merely from historical Revision History narrative), and is not a fabricated or assumed defect.**

## 3. REQ-12215 authoritative current status

**Implemented (engineering-complete), release-unverified.**

Advanced by **GOV-016** (2026-08-03) from "not implemented," citing ET-063/IR-078/IR-079's real, independently-reproduced OS-subprocess launch/GUI-readiness/clean-exit evidence — this is the literal Windows 11 Smoke Test named by RCR-007/ADR-0012 D12/Phase K item 7. **GOV-017** explicitly states "REQ-12213 and REQ-12215's own recorded states are unchanged by GOV-017." No cycle after GOV-016 altered this status. GOV-018 does not alter it either.

## 4. RB-5 status

**Discharged**, by GOV-016, unaffected by GOV-017 ("RB-2 through RB-12 ... remain exactly as GOV-016 last recorded them" — RB-5 is not in that "unaffected" set only because GOV-016 had already discharged it in the same cycle it discharged RB-1; GOV-017's ratification passage names only RB-1 for qualification, leaving RB-5's discharge untouched and unqualified). GOV-018 preserves this exactly.

## 5. RB-10 historical definition

`IR-058` §23: **RB-10 — "REQ-12214..REQ-12217 not implemented" — Standing.** A four-member aggregate, defined when all four (checksum, smoke test, security review, disclosure) were simultaneously unimplemented (2026-07-29).

## 6. RB-10 current defect

The four-member range text ("REQ-12214..12217") was carried forward unchanged through GOV-016 and GOV-017's own live Catalog/Matrix prose, even though REQ-12215 — one of the four — was advanced to "implemented (engineering-complete), release-unverified" by GOV-016 in the same governance cycle. Both authoritative living documents therefore simultaneously stated, in un-dated present-tense text: (a) REQ-12215 is implemented, and (b) REQ-12214..12217 [including REQ-12215] remain not implemented. This is a **Requirement status contradiction manifesting as a Release Blocker membership defect** in RB-10's carried-forward description — not a pure wording ambiguity, since the two statements cannot both be true of the same document at the same time.

**Why prior reviews did not catch it (observed, not speculated):** every review from IR-080 onward that examined RB-2..RB-12 did so via a **byte-for-byth diff against the immediately preceding commit**, confirming the text was not *edited* by the cycle under review — a check for unauthorized change, not for continued internal accuracy of text that was never edited in the first place. IR-080 §154 states this method explicitly. GOV-017's own Work Order explicitly scoped RB-2 through RB-12 as "unaffected, remain exactly as GOV-016 last recorded them" — i.e. deliberately out of scope for re-examination. No cycle between GOV-016 and IR-083 had RB-10's own internal consistency against REQ-12215 in its authorized scope.

## 7. RB-10 corrected membership

**REQ-12214, REQ-12216, REQ-12217** — independently re-confirmed this session, not assumed:

| Requirement | Independently re-confirmed current status | Source |
|---|---|---|
| REQ-12214 (SHA-256 checksum) | Not implemented — no checksum published anywhere in the Repository | Catalog Constraints bullet, unchanged by this cycle; no `RB-4`/checksum evidence found in `docs/`, `tasks/`, or Git objects |
| REQ-12216 (offline security/dependency review) | Not implemented — no v0.3.0-scoped offline security review record exists | Catalog Constraints bullet, unchanged; `RB-6` independently confirmed Standing |
| REQ-12217 (unsigned-binary/SmartScreen disclosure) | Not implemented — no disclosure document exists in `docs/` or elsewhere | Catalog Constraints bullet, unchanged; `RB-8` independently confirmed Standing |

REQ-12215 is **excluded** from this range — it is separately, correctly recorded as implemented (engineering-complete), release-unverified, per §3 above.

**RB-10 itself remains Standing.** GOV-018 does not discharge RB-10 — three of its four original constituents are still not implemented.

## 8. RB-10 aggregation logic

Independently determined from IR-058 §23 (RB-10's own original definition) and every subsequent citation of RB-10 through IR-081: **RB-10 is a pure aggregate of its named constituent Requirements** (REQ-12214, REQ-12216, REQ-12217, after this cycle's correction) — no document anywhere in the Repository states an additional, independent discharge criterion for RB-10 beyond "these Requirements are implemented." Consequently:

- Implementing any single one of REQ-12214/REQ-12216/REQ-12217 does **not** by itself discharge RB-10.
- RB-10 may only be recorded Discharged once **all three** are implemented **and** a future GOV cycle performs the same kind of explicit reconciliation GOV-016 performed for RB-1/RB-5 — a disclosed judgment call, not a mechanical inference from this record.
- Note, disclosed for completeness: REQ-12214/REQ-12216/REQ-12217 individually correspond 1:1 to Release Blockers **RB-4** (checksum), **RB-6** (offline security review), and **RB-8** (unsigned-binary/SmartScreen disclosure) respectively. RB-10 is therefore observably redundant with RB-4+RB-6+RB-8 taken together, but this record does not merge, rename, or discharge any of RB-4, RB-6, RB-8, or RB-10 on that basis — it only narrows RB-10's own stated membership text to match its own already-established constituents.

## 9. Files changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — Document Metadata Version `1.19.0` → `1.20.0`; one in-place correction to the REQ-12201..12222 Constraints bullet's live (non-Revision-History) text; one appended reconciliation passage at the end of the same bullet; one new Revision History row (`1.20.0`) |
| `spec/governance/traceability-matrix.md` | Modified — one in-place correction and one appended passage in the GOV-008 narrative paragraph (line 403); two in-place corrections and one appended closing note in the REQ-12201..12222 row's Status cell (line 407) |
| `tasks/GOV-018-...-work-order.md` | Created |
| `tasks/GOV-018-...-execution-record.md` | Created (this file) |

`git diff --name-only` (post-edit, pre-commit): exactly `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md`. No `desktop_app/**`, ADR, RCR, test file, `pyproject.toml`, or sealed ET/IR/GOV document appears. `wheelhouse/` remains untracked, untouched.

## 10. Catalog changes (detail)

1. **Version**: `1.19.0` → `1.20.0`.
2. **In-place correction**, REQ-12201..12222 Constraints bullet: the un-scoped, present-tense sentence *"REQ-12214..12217 remain **not implemented**. A Report Preview..."* (appearing directly after the sentence recording REQ-12215's advancement) is replaced with an explicit REQ-12215-preserving, range-corrected statement, plus a forward pointer to this reconciliation.
3. **Appended passage** at the end of the same Constraints bullet, disclosing GOV-018's own reconciliation, its scope, and its non-effect on REQ-12215/RB-5/RB-10/every other blocker.
4. **New Revision History row**, `1.20.0`, dated 2026-08-03, summarizing this cycle.
5. **Left deliberately unchanged** (judgment call, disclosed): the one remaining live "REQ-12214..12217 remain not implemented" occurrence, which appears in a sentence grammatically scoped to *"This Freeze [GOV-015's own Freeze registration, 2026-08-01] ... is explicitly not a release-readiness claim: REQ-12214..12217 remain not implemented..."* — a dated, historically-scoped statement of what was true *at GOV-015's own time*, before GOV-016's later advancement of REQ-12215. Editing it would risk misrepresenting what GOV-015 itself recorded, which this cycle's Work Order §6/R-6 does not authorize. All other remaining occurrences of the phrase are confined to the dated Revision History table (rows 1.14.0 through 1.19.0), which are left untouched as historical record for the same reason.

## 11. Matrix changes (detail)

1. **In-place correction**, GOV-008 narrative paragraph (line 403): the clause *"REQ-12212 remains exactly as GOV-014 left it; REQ-12214..12217 remain not implemented; every other Release Blocker..."* is corrected to explicitly preserve REQ-12215's advanced status and narrow the range to REQ-12214/12216/12217, with a forward pointer to GOV-018.
2. **Appended passage** at the end of the same paragraph, disclosing GOV-018's reconciliation.
3. **In-place correction**, REQ-12201..12222 row Status cell (line 407): the combined clause *"REQ-12214..12217 remain not implemented. No checksum, Windows 11 smoke test, offline security review, SBOM, unsigned-binary/SmartScreen disclosure, or v0.3.0 Release Gate exists"* is corrected to (a) explicitly preserve REQ-12215's status and narrow the range, and (b) remove the factually false "Windows 11 smoke test" from the list of things that do not exist, replacing it with an explicit pointer to RB-5's Discharged status recorded later in the same cell.
4. **In-place addition**, the "RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11 all stand" clause: RB-10 is annotated in place with its narrowed membership and a note that partial completion does not discharge it.
5. **Appended closing note** immediately after "Release blocking: Yes" at the end of the Status cell, summarizing GOV-018's scope and non-effect.

## 12. Work Order / Execution Record summary

Work Order authorized four files only (Catalog, Matrix, this Work Order, this Execution Record); no other file touched. All R-1..R-9 requirements (Work Order §3) independently verified met by this record's §3–§8 above. No Stop Condition (Work Order §4) was triggered — the contradiction was independently confirmed to exist, from primary sources, before any edit was made.

## 13. Session-level review result

Performed within this same session, after the edits, before commit:

| Question | Answer |
|---|---|
| 1. Is the contradiction actually eliminated? | **Yes** — every live (non-historically-scoped) occurrence of "REQ-12214..12217 remain not implemented" in both files was located by exhaustive string search (`REQ-12214..12217 remain`) and either corrected in place or found to already be a genuinely dated, historically-scoped statement (GOV-015's own Freeze narrative in the Catalog; the Revision History tables in both documents). Every explicit "REQ-12215" status mention in both current files (10 in the Catalog, 10 in the Matrix, independently enumerated) now reads consistently: "implemented (engineering-complete), release-unverified." |
| 2. Was RB-10 wrongly discharged? | **No** — RB-10 is stated "Standing" in every location it is now mentioned (Catalog: 6 mentions, Matrix: 5 mentions, independently enumerated), with an explicit "does not discharge RB-10" clause attached to the narrowed-membership statement in both files. |
| 3. Was any other Requirement or Blocker accidentally changed? | **No** — `git diff` of both files was independently re-read in full; every edit is additive or narrowly substitutive within the REQ-12201..12222 / RB-10 passages only. No other REQ-ID, no RB-1..RB-4/RB-6..RB-12 status word, no ADR/RCR reference, and no other row of either document is touched. |
| 4. Was REQ-12215 downgraded back to "not implemented"? | **No** — every REQ-12215 mention, independently re-enumerated (§ above), states "implemented (engineering-complete), release-unverified." None states "not implemented" as a current claim. |
| 5. Was a release-readiness overclaim produced? | **No** — every new passage this cycle wrote explicitly states "changes no Requirement's or Release Blocker's recorded state," "makes no release-readiness claim," or equivalent; `v0.3.0 remains not release-ready` is preserved verbatim in the Matrix Status cell. |
| 6. Did any edit fall outside the authorized files? | **No** — `git status --short` after editing shows exactly `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (both modified), plus the two new `tasks/GOV-018-...` files and the pre-existing `?? wheelhouse/`. Nothing else. |
| 7. Are the Catalog, Matrix, and this Execution Record mutually consistent? | **Yes** — RB-10's corrected membership (REQ-12214, REQ-12216, REQ-12217) is stated identically in the Catalog, the Matrix (two locations), and this record (§7). REQ-12215's status and RB-5's status are stated identically across all three. |

**No Defect found. No further correction required before closing this cycle.**

## 14. Targeted test results

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
```
`1 passed` — this test compares Git blob SHAs of the Catalog/Matrix between two fixed historical commits (ET-061-R1 and its parent); it is unaffected by live-file content changes made after those commits, and correctly remains passing.

## 15. Full regression result

```
.venv\Scripts\python.exe -m pytest -q
```
`557 passed, 7 skipped, 2 warnings, 0 failed` — identical to the pre-edit baseline (§1). **No new failure introduced. No skip/xfail added.**

## 16. `pip check`

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

## 17. `git diff --check`

Clean, exit 0.

## 18. Release-readiness boundary

This cycle makes **no** release-readiness claim. It does not claim v0.3.0 is release-ready, does not discharge RB-10 or any other Release Blocker, does not advance any Requirement's implementation state (REQ-12215's state is preserved, not newly advanced), and does not begin RB-8 disclosure authoring, RB-4 checksum work, RB-6 security review, RB-7 SBOM, RB-12 engineering work, Release Gate definition, Security work, SBOM work, push, tag, or Release. `v0.3.0 remains not release-ready` is preserved verbatim in the Matrix Status cell.

## 19. Final Git state (pre-commit)

```
git status --short
 M spec/04-requirements-catalog.md
 M spec/governance/traceability-matrix.md
?? tasks/GOV-018-reconcile-rb-10-requirement-membership-and-req-12215-status-consistency-work-order.md
?? tasks/GOV-018-reconcile-rb-10-requirement-membership-and-req-12215-status-consistency-execution-record.md
?? wheelhouse/ (pre-existing, untouched)
```

## 20. Final status

```
Complete
```

## Traceability

GOV-018 (this record); GOV-018 Work Order (Authorized, unedited); trigger: user-issued instruction, independently re-derived this session; **RCR-007** (Approved, unmodified) REQ-12214/12215/12216/12217; **IR-058** §23 (RB-10's original definition, unmodified); **ET-063** (Closed, unmodified, commit `9894068d38044ebb1c5b1e10f44880747f64fee9`); IR-078, IR-079 (unmodified); **GOV-016** (unmodified, commit `d91d2763907beaf33e54622049155e7a44bd8299`) — the cycle that advanced REQ-12215 and discharged RB-5, and whose own live-Catalog/Matrix prose is the source of the carried-forward stale range; **IR-080** (unmodified) — whose byte-diff-only method is the disclosed, non-speculative reason the contradiction was not caught earlier; **GOV-017** (unmodified, commit `f639a0ef54ffca4d88afe0760eea15daa9274d58`); **IR-081** (unmodified); **ET-064**, **IR-082**, **IR-083** (all unmodified, unrelated to this reconciliation); DOC-004 **v1.19.0 → v1.20.0** (`spec/04-requirements-catalog.md`); `spec/governance/traceability-matrix.md` (GOV-008 section, modified by this cycle; top-level Document Metadata Version left at `1.0.0`, matching this Repository's own established practice of not bumping that field for GOV-008-section-only changes); REQ-12215 (**unchanged**, implemented (engineering-complete), release-unverified); RB-5 (**unchanged**, Discharged); RB-10 (**Standing**, membership corrected to REQ-12214/REQ-12216/REQ-12217); RB-1..RB-4, RB-6..RB-9, RB-11, RB-12 (**all unchanged**); Security/SBOM, Release Candidate, checksum publication, code signing, push, tag, GitHub Release, RB-8 disclosure authoring (**not started, not authorized, out of scope**); a future organization-independent review of this GOV-018 cycle (**recommended, not performed here**).
