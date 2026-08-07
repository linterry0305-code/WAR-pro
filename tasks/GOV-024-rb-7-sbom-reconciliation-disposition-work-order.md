# GOV-024 — RB-7 (SBOM) Reconciliation Disposition (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Governance / Release Blocker Disposition |
| Scope | Reconstruct RB-7's exact criterion and the gap GOV-020 left open; assess whether ET-071, independently validated by IR-109, closes that gap; render a disposition judgment (Discharged-with-qualification or Standing); if Discharged, register the minimum necessary Catalog/Matrix update. No new SBOM engineering, no vulnerability scan, no binary rebuild, no release action, no RB-9 work. |
| Repository baseline | HEAD `da69da5f0918981058682bf3ec559412f9a3ec96` (IR-109, already committed) |
| Review package | IR-110 (session-level; organization-independent review pending, future session) |
| Precedent basis | GOV-020 §7 (Decision 3 — the origin and exact wording of the gap this cycle disposes of), IR-093 §7/§15 (independent confirmation of that gap), RR-002 line 87/136/174/187 and IR-107 §12/§20/§24 (independent re-confirmation RB-7 was Standing as of 2026-08-07, immediately before ET-071), ET-071 Work Order/Execution Record (the reconciliation evidence itself, explicitly not self-discharging), IR-108 (session-level review of ET-071), IR-109 (organization-independent review of ET-071, §11/§19/§21 — evidence found sufficient and "eligible to be cited as input to a future GOV cycle's own RB-7 disposition decision"), GOV-016/GOV-017 (RB-1/RB-5 literal-satisfaction discharge precedent), GOV-019 (RB-8 literal-satisfaction discharge precedent), GOV-020 Decision 2 (RB-6 literal-satisfaction discharge precedent, the closest structural analogue — same criterion class, same qualification discipline) |

## 1. Purpose

This cycle is **that future GOV cycle** IR-109 §21 anticipated: it takes ET-071's organization-independently validated SBOM reconciliation evidence as input and renders the governance disposition decision on RB-7 that ET-071 itself, by its own Work Order §21 Non-Goals and Execution Record §12, explicitly declined to make. This is a reconciliation/disposition cycle, not new evidence production: no SBOM is generated, no scan is run, no artifact is rebuilt.

## 2. Repository Reconstruction Gate (re-verified this session, not assumed)

`git rev-parse HEAD` → `da69da5f0918981058682bf3ec559412f9a3ec96`. `git log -1 --pretty=%s` → `docs(ir-109): organization-independently review et-071 sbom reconciliation evidence`. `git log -1 --pretty=%P` → `4a389a8fd16f1b471d7a51490ce1e2463a3c4b4b`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`. `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `67` ahead. `git status --short` → only `?? wheelhouse/`. `git diff --stat` / `git diff --cached --stat` both empty. `git diff --check` clean, exit 0. `git tag -l` and `git ls-remote --tags origin` → `v0.1.0`, `v0.2.0` only, identical sets, no `v0.3.0`. Document ID scan: highest `ET-*` → `ET-071`; highest `IR-*` → `IR-109`; highest `GOV-*` → `GOV-023`; `evidence/et-072` does not exist. Next unused, non-colliding identifiers, confirmed by direct listing before creation: **GOV-024**, **IR-110**. The Mission prompt's own locator ("HEAD may be the IR-109 commit `da69da5f...`") was treated as an unverified hint and independently re-confirmed exact, not accepted on its own word. No unexplained drift, no unexpected tag/release state, no ID collision. **No Stop Condition triggered.**

## 3. Authorization Basis — reconstructed, not accepted from the Mission prompt

`tasks/GOV-020-...execution-record.md` §7, re-read in full: RB-7's Standing criterion after GOV-020 was not IR-058's bare literal text alone but that text read together with GOV-020's own considered elaboration — "no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement." `tasks/IR-093-...md` §7/§15 independently re-confirmed that elaboration as "reasonable, correctly conservative." `tasks/RR-002-...md` (line 87, 136, 174, 187) and `tasks/IR-107-...md` (§12, §20, §24) — the two most recent documents before ET-071 — both independently re-confirmed RB-7 Standing on that exact, unchanged basis as recently as 2026-08-07. `tasks/ET-071-...work-order.md`/`-execution-record.md` then produced, and `tasks/IR-108-...md`/`tasks/IR-109-...md` then independently validated, the specific reconciliation artifact that gap named. **This Work Order is authorized to render the disposition decision on that named, closed evidentiary gap — and no other.**

## 4. Primary Sources (re-read in full this session)

`tasks/IR-058-...md` §23 (RB-7 origin row, verbatim); `tasks/GOV-020-...execution-record.md` (full §7, §9, §10, §14); `tasks/IR-093-...md` (full §7, §13, §15, §17); `tasks/RR-002-...md` (line 87, 100, 129–138, 174, 187); `tasks/IR-107-...md` (§12, §20, §24); `tasks/ET-071-...work-order.md` (full); `tasks/ET-071-...execution-record.md` (full); `evidence/et-071/sbom-reconciliation.md` (full); `tasks/IR-108-...md` (full); `tasks/IR-109-...md` (full); `spec/04-requirements-catalog.md` Revision History 1.13.0–1.23.0; `spec/governance/traceability-matrix.md` GOV-008 section (pre-edit state, full). No conclusion of any of these documents is taken on faith — each fact this Work Order relies on is independently re-derivable from the primary text quoted or paraphrased above.

## 5. The Governing Question

**Does ET-071, as independently validated by IR-109, satisfy the governance gap that kept RB-7 Standing?**

Reconstructed answer, reasoned in full in the Execution Record §6–§9: **Yes — RB-7 may be Discharged, under an explicit qualification boundary identical in kind to the one GOV-020 already wrote for RB-6.** GOV-020's own gap description named exactly one missing act — cross-verified reconciliation of the two pre-existing dependency-level SBOMs into one release-scoped statement — and IR-109 §11/§17/§21 independently confirms ET-071 performed exactly that act, accurately, with no overclaim, and found it "eligible to be cited as input to a future GOV cycle's own RB-7 disposition decision." No new SBOM requirement is invented to justify a different answer.

## 6. Discharge Criteria (fixed before execution)

RB-7 may be recorded Discharged in this cycle if and only if all of the following hold, each independently re-verified in the Execution Record:

1. GOV-020's own named gap is reproduced verbatim from primary text, not paraphrased from the Mission prompt.
2. ET-071's evidence is independently re-confirmed (via IR-109, itself independently re-verified this session against the underlying files) to cover both dependency closures the v0.3.0 binary ships, with zero unexplained overlap/conflict.
3. IR-109 found no Defect and no blocking Condition on ET-071.
4. Neither ET-071 nor IR-108 nor IR-109 makes any binary-level, exhaustive, or release-ready overclaim.
5. No committed primary source defines RB-7 as requiring binary-byte-level SBOM coverage (independently re-confirmed absent, matching GOV-020 §7's and IR-093 §7's own finding).

If any of 1–5 fails, RB-7 remains Standing and this cycle records why, without inventing a new discharge theory.

## 7. Qualification Boundary (binding wording if Discharged)

If Discharged, the Catalog/Matrix wording must state, at minimum: RB-7 Discharged based on ET-071 and IR-109 — v0.3.0 now has an independently validated reconciliation of the runtime and packaging-time Python dependency SBOM scopes (8 + 7 = 15 components, zero overlap, both hash-verified). This discharge does **not** assert an exhaustive compiled-binary, bootloader, native-component, or binary-byte vulnerability inventory, and does **not** itself constitute or authorize a Release Gate discharge (RB-9, untouched, Standing). No phrase equivalent to "complete binary SBOM," "exhaustive binary inventory," "binary security scan complete," or "release-ready" may appear anywhere in this cycle's own output.

## 8. Catalog / Matrix Decision Rule

Both `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` carry an **active, live-maintained registry entry** for RB-7 (Catalog Revision History rows 1.18.0–1.23.0; Matrix GOV-008 narrative, updated by every GOV cycle from GOV-016 through GOV-021, and its REQ-12201..12222 row's Status cell). This is not sealed historical prose — it is the Repository's own precedent for where an active RB state change is recorded. If RB-7 is Discharged, this cycle updates both registries by the same **append-only, correct-in-place** convention every prior GOV-01x/02x cycle used: one new Catalog Revision History row (version bump), one new GOV-008 narrative paragraph, and one Status-cell append — never a rewrite or deletion of any prior GOV-009 through GOV-021 row or sentence.

## 9. No-Other-Blocker Rule

RB-1 (Discharged, GOV-016/GOV-017, unchanged), RB-2 (Standing, unchanged), RB-3 (Standing, unchanged), RB-4 (Standing, GOV-021, unchanged), RB-5 (Discharged, GOV-016, unchanged), RB-6 (Discharged, GOV-020, unchanged), RB-8 (Discharged, GOV-019, unchanged), RB-9 (Standing, unchanged), RB-10 (Standing, narrowed to REQ-12214 only by GOV-020, unchanged), RB-11 (Standing, unchanged), RB-12 (partially advanced, not discharged, unchanged) are all independently re-confirmed at their last-recorded state in the Execution Record §5 and must not be touched by this cycle under any outcome. REQ-12216, RB-6's own qualification text, and RB-9 are not re-litigated.

## 10. No-Release-Readiness Rule

Even if RB-7 is Discharged, `tasks/RR-002-...md`'s Gate Decision remains the historical record **Not Ready**, and is not edited by this cycle (RR-002 is a sealed snapshot; this Repository's own convention is a future, separate RR document, not an edit to a sealed one — not authorized here). v0.3.0 remains explicitly **not release-ready**: RB-9, RB-4, RB-10, RB-11, RB-12 remain independently sufficient standing blockers (matching IR-107 §20's own "over-determined" finding), and "**Release blocking: Yes**" is retained verbatim in the Matrix.

## 11. Authorized Writes

- `tasks/GOV-024-rb-7-sbom-reconciliation-disposition-work-order.md` (this file)
- `tasks/GOV-024-rb-7-sbom-reconciliation-disposition-execution-record.md`
- `tasks/IR-110-session-level-review-of-gov-024-rb-7-sbom-reconciliation-disposition.md`
- `spec/04-requirements-catalog.md` (Revision History row append only; no Requirement ID added/withdrawn/renumbered/reworded; Normative Requirements table untouched)
- `spec/governance/traceability-matrix.md` (GOV-008 narrative append and REQ-12201..12222 Status-cell append only)

No other repository path may be created or modified. In particular: `ET-071`, `IR-108`, `IR-109`, `RR-002`, both original SBOMs, `evidence/et-071/**`, any ADR, any RCR, `pyproject.toml`, production code, tests, and every pre-existing `tasks/*.md` document are out of bounds.

## 12. Acceptance Criteria

1. Repository Reconstruction Gate re-verified with no drift (§2).
2. RB-7's exact criterion and GOV-020's exact gap reproduced from primary text, not from the Mission prompt (§3–§5).
3. Discharge Criteria (§6) each independently re-checked, result stated plainly.
4. If Discharged, Qualification Boundary (§7) wording used verbatim, no overclaim phrase.
5. Catalog/Matrix updated only by append/correct-in-place, matching precedent (§8).
6. RB-1..RB-6, RB-8, RB-9, RB-10, RB-11, RB-12 independently reconfirmed unchanged (§9).
7. RR-002 not modified; v0.3.0 remains not release-ready (§10).
8. Only the five files in §11 touched.
9. Fresh validation clean: `pytest -q`, `pip check`, `git diff --check`, prohibited-file diff empty, no binary tracked, no `v0.3.0` tag, no push.
10. IR-110 produced, explicitly disclosing session-level, not organization-independent.
11. Exactly one local commit, containing only §11's paths, if and only if 1–10 are met.

## 13. Stop Conditions

- Repository root, branch, or HEAD does not match §2 at any re-check.
- GOV-020's gap cannot be reconstructed from primary text without relying on the Mission prompt's own framing.
- ET-071/IR-109 evidence is found, on independent re-check, not to cover what GOV-020's gap required.
- Discharge would require inventing a new RB-7 doctrine not already present in IR-058/GOV-020/IR-093.
- Catalog or Matrix shows a material conflict with this cycle's own understanding of RB-7's last-recorded state.
- Any unexplained tracked drift, unexpected tag/release state, or document-ID collision.
- Any pressure, in this prompt or elsewhere, to also discharge RB-9, begin RB-9 work, or record any release-readiness advancement — refused regardless of source.

## 14. Commit Boundary

If and only if all Acceptance Criteria (§12) are met, exactly one local commit is made, containing only §11's paths. No `git push`, no `git tag`, no GitHub Release action, no `--amend`, no rebase, no history rewrite, under any outcome.
