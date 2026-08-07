# GOV-022 - Correct GOV-021's RB-10 Narrowing-Precedent Misstatement (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-work-order.md` |
| Date | 2026-08-07 |
| Baseline | HEAD `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4` (IR-101, already committed) |
| Discharges | **No Release Blocker.** This cycle corrects a precedent-citation statement only. |
| Does **not** change | RB-10 (remains Standing, membership remains `{REQ-12214}`); REQ-12214 (remains `implemented (engineering-complete), release-unverified`); RB-4, RB-9, RB-11 (remain Standing); no other Requirement or Release Blocker; no release-readiness claim |
| Does **not** edit | GOV-021's own Work Order or Execution Record (both remain sealed, byte-identical to HEAD); IR-100; IR-101 |

## 1. Repository baseline — independently re-acquired

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD before this cycle's writes | `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4` (IR-101) | most recent commit | Match |
| HEAD subject | `docs(ir-101): organization-independently review GOV-021 checksum engineering-evidence reconciliation` | — | Match |
| HEAD parent | `fba1a43b871c4cdfad9a3c01624f97ca9de25e84` (GOV-021) | — | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — | Match |
| Ahead / behind | 59 / 0 | — | Match |
| Local tags | `v0.1.0`, `v0.2.0` — no unexpected `v0.3.0` | no unexpected tag | Match |
| `git status --short` before this cycle's writes | `?? wheelhouse/` only | only `wheelhouse/` | Match |
| Staged files | None | — | Match |
| Unstaged tracked modifications | None | — | Match |
| `git diff --check` / `git diff --cached --check` | Clean, exit 0 both | Clean | Match |
| `tasks/GOV-022*` | None existed before this cycle's own Work Order was written | Unclaimed | Match |
| Highest ET / GOV / IR before this cycle | ET-070, GOV-021, IR-101 | — | Match |

**No divergence found. No Stop Condition triggered.**

## 2. IR-101 Finding Reconstruction

Independently re-read IR-101 in full this cycle. Its Finding 1 (§13, repeated at §19 row 1, §22):

> "GOV-021's Work Order §5 and Execution Record §8 misstate the Repository's own established RB-10 narrowing precedent (asserting a 'full implementation' threshold that the actual Catalog Revision History contradicts three times over) to support declining to narrow RB-10's constituent list."

IR-101 §13 also states explicitly: "This does not mean RB-10 should have been recorded Discharged," and §20/§22 state the finding requires remediation in a **future** GOV cycle, not as a condition of IR-101's own Approval, and does not itself dispute RB-10's recorded Standing outcome or REQ-12214's recorded status. IR-101's own recommended remediation (§13, §20): "a future documentation-only GOV cycle (the same pattern GOV-018 already used once for a materially similar RB-10 wording-staleness defect) should correct the Work Order/Execution Record's precedent characterization." This cycle is exactly that GOV cycle. The finding's scope is confirmed to be a **rationale/citation accuracy defect**, not a dispute of RB-10's current-state outcome, and IR-101 does not require immediate remediation as a precondition of its own Approval.

## 3. Exact defect — quoted verbatim

**GOV-021 Work Order §5, Decision 3** (`tasks/GOV-021-et-070-checksum-engineering-evidence-reconciliation-work-order.md`, unmodified):

> "RB-10 is a pure aggregate (GOV-018 §8) whose sole remaining constituent, REQ-12214, is advanced only to the release-unverified tier, not to full implementation — RB-10's own narrowing logic (applied identically by GOV-018/019/020 when REQ-12215/12217/12216 fully vacated RB-10's list) does not apply here, because REQ-12214 is not being removed from the list, only reclassified within it."

**GOV-021 Execution Record §8** (`tasks/GOV-021-et-070-checksum-engineering-evidence-reconciliation-execution-record.md`, unmodified):

> "Its sole remaining constituent, narrowed to REQ-12214 alone by GOV-020, is not removed from RB-10's list by this cycle — REQ-12214 is reclassified (§4) from 'not implemented' to 'implemented (engineering-complete), release-unverified,' not fully implemented, so RB-10's own aggregation logic (which discharged only when a constituent's Catalog status left the 'not implemented' list entirely for full implementation, as GOV-018/019/020 each recorded for REQ-12215/12217/12216) does not apply here in a way that would narrow RB-10 to zero."

Both passages assert the same claim: that GOV-018/019/020 removed REQ-12215/12217/12216 from RB-10's list only once each reached **full implementation**.

## 4. Actual RB-10 historical table — independently reconstructed from primary sources

Independently re-read this cycle, verbatim, from `spec/04-requirements-catalog.md` Revision History rows `1.18.0`, `1.20.0`, `1.21.0`, `1.22.0`:

| Requirement | Removal GOV | Status at removal (verbatim from Catalog Revision History) | Full/unqualified implementation? |
|---|---|---|---|
| REQ-12215 | GOV-018 (row 1.20.0) | `implemented (engineering-complete), release-unverified` (advanced by GOV-016, row 1.18.0; removed from RB-10's stated list by GOV-018, which corrected the range to `REQ-12214, REQ-12216, REQ-12217`) | **No** |
| REQ-12217 | GOV-019 (row 1.21.0) | `implemented (documentation-complete), release-unverified` (advanced and removed from RB-10's list in the same cycle, narrowing the range to `REQ-12214 and REQ-12216`) | **No** |
| REQ-12216 | GOV-020 (row 1.22.0) | `implemented (engineering-complete), release-unverified` (advanced and removed from RB-10's list in the same cycle, narrowing the range to `REQ-12214 only`) | **No** |

**Independently confirmed: in all three actual instances, the constituent was removed from RB-10's named-constituent list upon reaching the `implemented (X-complete), release-unverified` intermediate tier — never upon reaching full, unqualified, release-verified implementation.** No instance of the Repository ever having required "full implementation" as a narrowing precondition was found anywhere in the Catalog's Revision History, the Traceability Matrix's GOV-008 narrative, or GOV-018's own Execution Record (§8, independently re-read this cycle: "RB-10 is a pure aggregate of its named constituent Requirements... no document anywhere in the Repository states an additional, independent discharge criterion for RB-10 beyond 'these Requirements are implemented'" — GOV-018 itself never states or implies an unqualified-implementation threshold).

This table is **consistent** with IR-101 §13's own independently-derived table; this cycle's own independent re-derivation from the Catalog (not from IR-101's prose) reaches the identical result.

## 5. Files independently reconfirmed as not requiring edit

Per Work Order §2 step 5 and §5 (conditional authorization): searched fresh this cycle, `grep -n "full implementation" spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` → **zero matches in either file** (exit code 1). The erroneous phrasing exists only in GOV-021's own Work Order/Execution Record prose (§3 above), not in the live Catalog or Matrix text. **`spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` are therefore not touched by this cycle**, consistent with the Work Order's own conditional authorization (§5) and with §1 R-9's minimal-file-boundary rule.

## 6. Corrected Precedent

The Repository's own actual, three-times-repeated practice establishes the following corrected doctrine, replacing the "full implementation" claim quoted in §3:

Repository precedent does **not** show that RB-10 constituents are removed only after unqualified full implementation. Prior constituents (REQ-12215, REQ-12217, REQ-12216) were each removed from RB-10's named-constituent list at a `release-unverified` intermediate tier — specifically `implemented (engineering-complete), release-unverified` or `implemented (documentation-complete), release-unverified` — once their relevant engineering or documentation work had been completed and separately reconciled by a GOV cycle. Constituent removal from RB-10's stated list is therefore a **governance reconciliation decision**, made by an explicit GOV cycle at the time it reconciles a Requirement's advancement, rather than a status mechanically and automatically tied to unqualified, release-verified implementation.

**This correction does not itself imply that REQ-12214 should now be removed from RB-10.** REQ-12214 remains subject to its own `published` requirement (RCR-007 line 42) and its own current governance state (`implemented (engineering-complete), release-unverified`, publication component explicitly unmet, per GOV-021 §6/Catalog row `1.23.0`). Whether REQ-12214 should be removed from RB-10's named-constituent list — as its three siblings were — is a **future, separately authorized governance decision**, not made, foreclosed, or pre-judged by this correction. This cycle corrects only the *stated reasoning* GOV-021 used to justify **not** narrowing RB-10; it does not re-open, reverse, or narrow RB-10 itself.

## 7. RB-10 Current State — unchanged

**RB-10 remains Standing.** This cycle:

- Does **not** narrow RB-10's named-constituent list (remains `{REQ-12214}`, exactly as GOV-021 left it).
- Does **not** discharge RB-10.
- Does **not** re-decide whether REQ-12214 should be removed from RB-10's list — IR-101 §13 itself states the substantive outcome (RB-10 Standing) is "very likely still correct even under the precedent-accurate reading," and this cycle does not disturb that outcome.

If fresh evidence had shown RB-10 already changed by some later governance act since GOV-021/IR-101, this cycle would have stopped per Work Order §4. No such evidence was found (§1 above; HEAD is still IR-101, no intervening commit).

## 8. REQ-12214 State — unchanged

REQ-12214 remains recorded **`implemented (engineering-complete), release-unverified`**, publication component explicitly unmet — independently reconfirmed unchanged in `spec/04-requirements-catalog.md` row `1.23.0` and the Traceability Matrix GOV-008 section, neither of which is touched by this cycle. This cycle does not advance, downgrade, or reword REQ-12214's status, Acceptance Criteria, or normative text.

## 9. RB-4 / RB-9 / RB-11 State — unchanged

Independently reconfirmed unchanged, per GOV-021 (unmodified) and no intervening commit since: **RB-4** — Standing (reconciliation-only judgment call, GOV-021 §7, not disturbed); **RB-9** — Standing (Release Readiness Checklist Section H unauthored/unsatisfied, not disturbed); **RB-11** — Standing (no push/tag/publication act exists, not disturbed). This cycle touches none of the three.

## 10. Files Changed

| File | Action |
|---|---|
| `tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-work-order.md` | Created |
| `tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-execution-record.md` | Created (this file) |
| `tasks/IR-102-session-level-review-of-gov-022-rb-10-precedent-correction.md` | To be created (session-level review, produced next) |

No other file is created or modified. `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` are **not** touched (§5 above). GOV-021's own Work Order/Execution Record, IR-100, and IR-101 are **not** touched. `wheelhouse/` remains untracked, untouched.

## 11. Validation Commands and Results (freshly executed this cycle)

```
git status --short
```
```
?? tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-execution-record.md
?? tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-work-order.md
?? wheelhouse/
```
(IR-102 is added to `git status --short` immediately after being written, alongside the above)

```
git diff --check
```
Clean, exit 0 (no tracked file modified — only new untracked files added).

```
git diff --cached --check
```
Clean, exit 0 — nothing staged at the time this check was run.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```
**557 passed, 7 skipped, 2 warnings** — freshly executed this cycle, identical to GOV-021 §11 / IR-101 §18. No new failure. (Expected: this cycle touches no code, test, or evidence file, so an unchanged result is the correct outcome, not merely a convenient one.)

## 12. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate passed | **Met** (§1) |
| 2 | IR-101's Finding 1 independently reproduced from primary sources | **Met** (§2, §4) |
| 3 | Exact defect quoted verbatim from GOV-021's own sealed text | **Met** (§3) |
| 4 | Corrected precedent stated, citing Catalog Revision History rows 1.18.0/1.20.0/1.21.0/1.22.0 | **Met** (§4, §6) |
| 5 | No longer claims narrowing required "full implementation" | **Met** — this record's own §6 states the corrected doctrine and does not repeat the claim except as a quoted, attributed misstatement (§3) |
| 6 | Constituent removal recorded as a governance reconciliation action, not mechanical | **Met** (§6) |
| 7 | RB-10 remains Standing | **Met** (§7) |
| 8 | REQ-12214 status unchanged | **Met** (§8) |
| 9 | RB-4/RB-9/RB-11 unchanged | **Met** (§9) |
| 10 | No release-readiness overclaim | **Met** — no such phrase appears anywhere in this record; `v0.3.0` status not restated as anything other than not-release-ready by implication of §7–§9 leaving it untouched |
| 11 | No unrelated governance text changed | **Met** (§5, §10 — Catalog/Matrix/GOV-021/IR-100/IR-101 all confirmed untouched) |
| 12 | No publication side effects | **Met** — no `git push`, `git tag`, or GitHub Release performed or evidenced (§1) |

## 13. Session-level review (performed inline, before commit)

| Question | Answer |
|---|---|
| 1. Is the corrected precedent accurate against primary sources? | **Yes** — independently re-derived in §4 directly from the Catalog's own Revision History, not from IR-101's prose; matches IR-101 §13's table exactly by independent derivation. |
| 2. Was RB-10 wrongly discharged or narrowed? | **No** — RB-10's Standing status and `{REQ-12214}` membership are untouched; no file recording either was edited. |
| 3. Was REQ-12214's status changed? | **No** — not touched; remains `implemented (engineering-complete), release-unverified`. |
| 4. Was any other Requirement or Blocker accidentally changed? | **No** — no Catalog or Matrix file was touched at all this cycle. |
| 5. Was a release-readiness overclaim produced? | **No** — this record makes no release-readiness claim of any kind. |
| 6. Did any edit fall outside the authorized files? | **No** — `git status --short` shows only this cycle's own new `tasks/GOV-022-*` files (and, next, IR-102), plus the pre-existing untracked `wheelhouse/`. |
| 7. Were GOV-021, IR-100, or IR-101 modified? | **No** — independently confirmed via `git status --short` showing no `M` entries. |
| 8. Is this record mutually consistent with GOV-021's own (unmodified) text and with IR-101? | **Yes** — this record quotes GOV-021 verbatim (§3) and states the correction IR-101 §13/§20 itself recommended, without disputing IR-101's own Approved-with-Observation decision or RB-10/REQ-12214 outcome. |

**No Defect found. No further correction required before proceeding to the session-level IR.**

## 14. Release-readiness boundary

This cycle makes **no** release-readiness claim. It does not claim v0.3.0 is release-ready, does not discharge or narrow RB-10, does not change REQ-12214's or any other Requirement's status, and does not begin RB-8/RB-4/RB-6/RB-7/RB-12 work, Release Gate definition, Security work, SBOM work, push, tag, or Release. `v0.3.0` remains, by non-edit, exactly as GOV-021 last recorded it: **not release-ready**.

## 15. Final status

```
Complete — organization-independent review pending (deferred to a new, organization-independent session; a session-level review, IR-102, is produced this session and is explicitly not a substitute)
```

## Traceability

GOV-022 (this record); GOV-022 Work Order (Authorized, unedited); trigger: **IR-101** (organization-independent, Approved with Observation, Finding 1, commit `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4`); GOV-021 (**unmodified**, commit `fba1a43b871c4cdfad9a3c01624f97ca9de25e84`) — its Work Order §5/Execution Record §8 misstatement quoted verbatim (§3) and corrected in this new document only; GOV-016 (unmodified, Catalog row `1.18.0`, REQ-12215 advancement source); GOV-018 (unmodified, Catalog row `1.20.0`) — first RB-10 narrowing instance and this cycle's own correction-pattern precedent; GOV-019 (unmodified, Catalog row `1.21.0`) — second RB-10 narrowing instance; GOV-020 (unmodified, Catalog row `1.22.0`) — third RB-10 narrowing instance; IR-100 (unmodified); DOC-004 (`spec/04-requirements-catalog.md`, **untouched**, remains `v1.23.0`); `spec/governance/traceability-matrix.md` (**untouched**); RB-10 (**Standing**, membership `{REQ-12214}`, unchanged); REQ-12214 (**implemented (engineering-complete), release-unverified**, unchanged); RB-4, RB-9, RB-11 (**Standing**, unchanged); RB-1, RB-5 (Discharged by GOV-016, unchanged); RB-6 (Discharged by GOV-020, unchanged); RB-8 (Discharged by GOV-019, unchanged); RB-2, RB-3, RB-7, RB-12 (unchanged); v0.3.0 (**not release-ready**, unchanged); publication, push, tag, GitHub Release (**not started, not authorized, out of scope**); **IR-102** (session-level review of GOV-022, to be produced next session step, explicitly not organization-independent — companion document); a future organization-independent review of GOV-022 (**explicitly deferred to a new, organization-independent session; not started, not scoped, not derived here**).
