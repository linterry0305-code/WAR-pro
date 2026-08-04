# IR-086 — Organization-Independent Review of ET-065 Unsigned Binary and Windows SmartScreen Disclosure

| Field | Value |
|---|---|
| Status | **Approved** |
| Date | 2026-08-04 |
| Review type | Organization-independent review of ET-065 (source level) |
| Object under review | ET-065 Work Order, ET-065 Execution Record, `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`, commit `d3df094c023733eb9541823dd02a0742f6a3b55d` |
| Supporting evidence treated as input, not authority | IR-085 (self-disclosed non-independent, session-level review of ET-065) |

## 1. Review identity and purpose

This review independently verifies ET-065's authoring of the REQ-12217 / RB-8 unsigned-binary and Windows SmartScreen user disclosure document, following this Repository's own established two-tier discipline (session-level review, then organization-independent review) applied to every prior implementation/documentation-type cycle in this chain (ET-062/IR-074/IR-075; ET-063/IR-078/IR-079; ET-064/IR-082/IR-083). IR-085 is the tier-1 (session-level) review this record supplies the tier-2 (organization-independent) counterpart to.

## 2. Organization-Independence Preflight

Before any Repository access, this session answered the governing instruction's eight preflight questions, all in the negative except Q8:

| # | Question | Answer |
|---|---|---|
| 1 | Participated in ET-065 Work Order authoring/modification? | **No** |
| 2 | Participated in ET-065 Execution Record authoring/modification? | **No** |
| 3 | Participated in designing, authoring, or modifying any production code, tests, or governance document ET-065 touches? | **No** |
| 4 | Participated in IR-085 authoring/modification? | **No** |
| 5 | Transcript continuity with ET-065 authoring/execution or IR-085 review? | **No** — this is a fresh session with no memory of, and no transcript continuity with, the session(s) that authored/executed ET-065 or wrote IR-085. Commit `d3df094c0` and every task document under review were encountered only as objects under review, via fresh `git`/file-read operations performed in this session. |
| 6 | Conclusions formed from a prior session's internal reasoning or unfalsified content? | **No** — every fact in this record was independently re-derived this session from the Repository, Git objects, and freshly executed commands; the user's own review-instruction prompt supplied candidate SHAs/claims (ET-065, REQ-12217, RB-8, IR-085, IR-086) which were treated as unverified leads, not fact, until independently reproduced below. |
| 7 | Any other conflict of interest or independence defect? | **No** — none found. |
| 8 | Can conclusions rest solely on Repository, Git objects, and this session's own re-executed validation? | **Yes** |

**Preflight verdict: organization-independence conditions hold. Proceeding to Reconstruction, then to this review.** This satisfies the Repository's own established precedent for this determination (IR-075 §2, IR-079 §2, IR-083 §2, IR-084 §2): different working session, no participation in authoring/authorizing/executing/recording/reviewing/committing the object under review.

## 3. Repository baseline — independently re-acquired

| Check | Observed |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (full SHA) | `d3df094c023733eb9541823dd02a0742f6a3b55d` |
| HEAD subject | `docs(et-065): add unsigned binary and SmartScreen disclosure` |
| HEAD parent | `28669f8c2e29645aa6e8b5677d54105b24f68edd` (subject `docs(ir-084): independently review GOV-018 reconciliation`) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 41 / 0 |
| Tags (local) | `v0.1.0`, `v0.2.0` — no unexpected tag |
| Tags (remote, `git ls-remote --tags origin`) | `v0.1.0` (`37c9f8f6d…`, peeled `434cf37c0…`), `v0.2.0` (`5963d8141…`, peeled `e8e906ec9…`) — matches local, no unexpected remote tag |
| `git status --short` | `?? wheelhouse/` only |
| Staged files | None |
| Unstaged tracked files | None |
| Untracked files | Pre-existing `wheelhouse/*.whl` only (12 files, all dated 2026-07-22, unrelated to this cycle) |
| `git diff --check` | Clean, exit 0 |
| `tasks/IR-086*` | None existed before this record — identifier unclaimed, independently confirmed via `ls tasks \| grep -i IR-086` (no match) |
| ET/GOV/IR numbering | Highest ET = ET-065; highest GOV = GOV-018; highest IR = IR-085 before this record. One pre-existing, already-disclosed historical gap found and independently confirmed unrelated to this cycle: no standalone `IR-040` file exists (cited-but-never-filed since GOV-003/GOV-004/ADR-0009, 2026-07-24, explicitly documented as a "Known Governance Boundary" in at least six prior sealed records). No other gap, duplicate, or reserved-but-unfiled ID was found in the ET/GOV/IR sequences. |

**Baseline verdict: internally consistent with the review instruction's own unverified leads (ET-065 exists, IR-085 exists, IR-086 unclaimed). No discrepancy found. Proceeding.**

## 4. ET-065 commit-object review

`git show --name-status d3df094c0`, independently enumerated:

| Path | Action |
|---|---|
| `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` | Added |
| `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-execution-record.md` | Added |
| `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md` | Added |
| `tasks/IR-085-et-065-unsigned-binary-and-windows-smartscreen-disclosure-session-level-review.md` | Added |

Exactly these four paths — no more, no fewer. This matches the ET-065 Work Order §4 authorized-file list exactly (`docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`; the ET-065 Work Order; the ET-065 Execution Record; IR-085). Independently confirmed: no `desktop_app/**`, no `war_pro/**`, no test file, no `spec/04-requirements-catalog.md`, no `spec/governance/traceability-matrix.md`, no ADR, no RCR, no `pyproject.toml`, no `requirements-et026.txt`, no README, no other pre-existing sealed ET/IR/GOV document, and no `wheelhouse/**` entry appears in the commit. All four files were added in a single commit — no push, no tag (independently confirmed: `git ls-remote --tags origin` and local `git tag` both list only `v0.1.0`/`v0.2.0`; `origin/main` unchanged at `e8e906ec9`, ahead-count 41, one more than IR-084's own recorded 39 plus the ET-065 and this-commit deltas — consistent with exactly one new local commit since IR-084).

**No defect. Authorized-file boundary held exactly.**

## 5. REQ-12217 and RB-8 — independently re-derived from primary sources

- **RCR-007** line 45, independently read directly (`sed -n '45p' tasks/RCR-007-windows-desktop-mvp-authorization.md`): "REQ-12217 | The v0.3.0 Release Notes/Declaration SHALL disclose that the binary is unsigned and that Windows SmartScreen may warn on first run; neither document SHALL claim the binary is signed or has acquired SmartScreen reputation." — **verbatim match** to ET-065 Work Order §5 and to the disclosure document §8's citation.
- **ADR-0012** D5, independently read in full: states the same three disclosure obligations (unsigned, SmartScreen may warn, no signed/reputation claim) plus two out-of-scope items (checksum publication = REQ-12214, Windows 11 smoke test/offline scan = REQ-12215/12216) — consistent with ET-065's own scope boundary (§3 Non-goals).
- **IR-058** §23 (line 406, independently located under the `## 23. Release blockers` header spanning lines 393–412): `RB-8 | Unsigned-binary / SmartScreen user disclosure | Standing — no document exists` — **verbatim match**.
- **GOV-018 Execution Record** §7 line 80, independently read: `REQ-12217 (unsigned-binary/SmartScreen disclosure) | Not implemented — no disclosure document exists in docs/ or elsewhere | Catalog Constraints bullet, unchanged; RB-8 independently confirmed Standing` — matches ET-065's citation.
- **Requirements Catalog** (`spec/04-requirements-catalog.md`, Constraints bullet, independently read at HEAD's parent `28669f8c0` and confirmed unchanged at HEAD): "**REQ-12214, REQ-12216, and REQ-12217 remain not implemented**" (Revision 1.20.0, GOV-018).
- **Traceability Matrix** (`spec/governance/traceability-matrix.md`, GOV-008 section, independently read, unchanged before/after ET-065): "**REQ-12214, REQ-12216, and REQ-12217 remain not implemented**"; RB-10 "Standing — GOV-018 narrows its remaining constituent Requirements to REQ-12214, REQ-12216, and REQ-12217"; RB-8 not separately listed as discharged anywhere.

**Independently confirmed: at ET-065's own baseline (commit `28669f8c0`), REQ-12217 was Not implemented and RB-8 was Standing, exactly as the Work Order and Execution Record state. Both remain unchanged at current HEAD — ET-065's commit does not touch either registry file (§4).**

## 6. Disclosure-document independent content review

The full text of `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` was independently read end to end (not summarized from IR-085's prose), against the same eight questions IR-085 itself used, re-derived directly from the document text and cross-checked against primary sources:

| # | Question | Independent finding |
|---|---|---|
| 1 | Faithfully satisfies REQ-12217? | **Yes.** §3 bullet 1 states the binary is unsigned unconditionally; §3 bullet 2 uses "may" (not "will") for SmartScreen, matching REQ-12217's own qualified phrasing; §3 bullet 4 and §5 both explicitly disclaim any signed/reputation claim. |
| 2 | Overstates binary safety? | **No.** §3 explicitly states the converse of a safety guarantee in both directions ("a warning is not itself a malware verdict"; "no warning ... does not mean the binary has been confirmed safe"). |
| 3 | Encourages disabling/bypassing protection? | **No.** §4 items 5–6 and §5 contain explicit negative statements, not mere silence. |
| 4 | Fabricates checksum/URL/publisher/signing status? | **No.** Independently re-ran the three greps directly against the committed file (§7 below); the one URL present (`https://github.com/linterry0305-code/WAR-pro/issues`) was independently cross-checked against this session's own fresh `git remote -v` output (`https://github.com/linterry0305-code/WAR-pro.git`) — genuine, not fabricated. No checksum value or signing/publisher assertion appears anywhere. |
| 5 | Wrongly claims RB-8 formally discharged? | **No.** §6 states explicitly: "Whether Release Blocker RB-8 itself may be recorded Discharged is a governance determination reserved to a future GOV reconciliation cycle ... This document is the disclosure artifact that reconciliation would evaluate; it is not itself that determination." |
| 6 | Release-readiness overclaim? | **No.** §6 quotes the Traceability Matrix's own current text ("v0.3.0 remains not release-ready") verbatim and lists seven still-standing blockers by name. |
| 7 | Out-of-scope file touched? | **No** — see §4 above; exact four-file match. |
| 8 | Terminology consistent with Repository usage? | **Yes.** All identifiers (REQ-12217, RB-8, RCR-007, ADR-0012 D5, IR-058 §23, GOV-018, IR-084) independently cross-checked against their primary sources (§5 above) and found to be cited with matching identifiers and, where quoted, matching verbatim text. |

**No Defect on any of the eight questions, independently re-derived rather than accepted from IR-085's own summary.**

## 7. Safety-boundary verification (independently re-run this session, against the committed file)

```
git remote -v
origin  https://github.com/linterry0305-code/WAR-pro.git (fetch)
origin  https://github.com/linterry0305-code/WAR-pro.git (push)
```

```
grep -n "https://\|http://" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
61:`https://github.com/linterry0305-code/WAR-pro/issues`
```
One match; matches `origin`'s own verified URL plus GitHub's standard `/issues` path — not fabricated.

```
grep -in "checksum\|sha-256\|sha256" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
```
Five matches (lines 18, 36, 45, 53, 76), each independently read: every one states a checksum does not yet exist or names RB-4/REQ-12214 as Standing/Not implemented. No hex or numeric checksum value appears.

```
grep -in "signed\|signature\|certificate\|publisher" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
```
Matches independently re-read across the document (§1, §3, §5, §8, Traceability): every occurrence states the binary is unsigned or has no certificate/publisher, or disclaims asserting one. No signing status, certificate, or publisher identity is asserted as existing.

**No defect. Matches IR-085 §5's own claim, independently reproduced from the committed file rather than accepted from IR-085's or the Execution Record's narrative.**

## 8. Existing-document / duplicate-source-of-truth check — independently re-run, with one discrepancy found

```
grep -rli "smartscreen\|unsigned" --include="*.md" . | grep -v "^\./tasks/"
./adr/ADR-0012-windows-desktop-mvp-architecture.md
./docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
./spec/04-requirements-catalog.md
./spec/governance/traceability-matrix.md
```
Independently reproduced: identical result set to ET-065 Execution Record §3 and IR-085 §5 (the new disclosure document itself now appears, as expected, alongside the same three pre-existing governance/architecture references; none of the three pre-existing files is itself a user-facing disclosure document). **No duplicate found — confirmed.**

```
git ls-tree -r --name-only 28669f8c2e29645aa6e8b5677d54105b24f68edd -- docs/ | wc -l
56
git ls-tree -r --name-only d3df094c023733eb9541823dd02a0742f6a3b55d -- docs/ | wc -l
57
```

**Discrepancy found:** ET-065 Execution Record §3 states "54 pre-existing entries independently reviewed" in `docs/`. Independently re-counted directly from the Git tree object at ET-065's own baseline commit (`28669f8c0`, before any ET-065 write): **56** pre-existing entries, not 54 — a two-file undercount in the Execution Record's own narrative. The `diff` between the parent and HEAD trees confirms exactly one file was added (`docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`), so the post-cycle count (57) and the added-file identity are both correct; only the pre-existing baseline count named in the narrative is wrong.

This does **not** propagate into a substantive defect: the authoritative duplicate-detection method the Work Order itself specifies (§7) is the content grep above, not a raw file count, and that grep was independently re-run twice — once accepting IR-085/the Execution Record's own reported result, once fully independently in §8 here — with an identical, correct "no duplicate" result both times. A raw `ls docs/` count is descriptive color in the narrative, not the mechanism the "no duplicate" finding actually rests on.

**Classification: Informational.** A factual miscount in the Execution Record's own supporting narrative (56 actual vs. 54 claimed); does not affect the substantive "no duplicate disclosure document" finding, which rests on the grep method and is independently reconfirmed correct in this review.

## 9. Requirements Catalog / Traceability Matrix independence check

```
git diff --name-only 28669f8c2e29645aa6e8b5677d54105b24f68edd d3df094c023733eb9541823dd02a0742f6a3b55d
docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-execution-record.md
tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md
tasks/IR-085-et-065-unsigned-binary-and-windows-smartscreen-disclosure-session-level-review.md
```
Neither `spec/04-requirements-catalog.md` nor `spec/governance/traceability-matrix.md` appears in this diff. Independently confirmed via `git show <rev>:<path> | sha256sum`-equivalent blob comparison (`git rev-parse <rev>:<path>`): both files' blob SHAs are identical at parent and at HEAD.

**Finding: neither authoritative registry was touched by ET-065. Confirmed.**

## 10. Fresh, independently re-executed validation

Executed fresh this session, current HEAD (`d3df094c0`), primary working tree (read-only with respect to tracked files; `git status --short` identical before and after):

```
.venv\Scripts\python.exe --version
Python 3.14.2
.venv\Scripts\python.exe -m pytest --version
pytest 9.1.1
```

```
.venv\Scripts\python.exe -m pytest -q
557 passed, 7 skipped, 2 warnings in 2.41s
```
Identical to the count both the ET-065 Execution Record §8 and IR-085 §11 report. Both warnings are the pre-existing, unrelated `jsonschema.RefResolver` `DeprecationWarning`s from `tests/test_knowledge_repository_runtime.py:7`. No new failure, no new skip/xfail.

```
.venv\Scripts\python.exe -m pip check
No broken requirements found.
```

```
git diff --check
```
Clean, exit 0 (working tree); also independently confirmed clean between the parent and HEAD commit trees via the commit-object review in §4.

**No defect. Full regression is independently reproduced at zero new failures; nothing hidden or diverging from the claimed baseline.**

## 11. Release-blocker and requirement-status analysis

Independently re-confirmed, distinguishing what ET-065 actually changed from what it did not:

| Item | Independently confirmed state after ET-065 |
|---|---|
| REQ-12217 (Catalog/Matrix recorded status) | **Not implemented** — unchanged by ET-065 (§9); this document is new *evidence*, not a Catalog edit |
| RB-8 | **Standing** — unchanged; ET-065's own Work Order §6, Execution Record §13, and the disclosure document §6 all explicitly disclaim discharging it, reserving that determination to a future GOV cycle |
| RB-10 (REQ-12214/12216/12217 aggregate) | **Standing** — unchanged; not discharged by partial completion of one constituent |
| RB-4 (checksum), RB-6 (offline security review), RB-7 (SBOM), RB-9 (Release Gate), RB-11 (push/tag/Release authorization), RB-12 (engineering work) | **Unchanged** — none touched, referenced only as still-standing in the new document's own scope boundary |
| Code signing | **Not introduced.** No certificate, signing tool, or signing configuration was added anywhere in the diff (§4). |
| SHA-256 checksum | **Not generated or published.** No hex value appears anywhere in the new document (§7). |
| v0.3.0 release readiness | **Unchanged: not release-ready** — independently confirmed the Traceability Matrix's own live text still reads "v0.3.0 remains not release-ready", byte-identical before and after this cycle (§9). |

**No release-blocker state was advanced, discharged, or weakened by ET-065. No overclaim of any kind was found.**

## 12. Overclaim assessment

Specifically checked, per the governing instruction's own distinctions, whether ET-065 or its supporting records conflate "disclosure document written" with any of: binary signed, SmartScreen will not warn, Windows reputation established, installer/distribution trusted, or release-ready. **None of these conflations was found anywhere** — the disclosure document itself (§5 above), the Work Order (§12 "Release-readiness boundary"), and the Execution Record (§13) all explicitly and repeatedly state the opposite. The single narrative miscount found (§8) is a file-count error, not a scope, safety, or release-readiness overclaim.

**No overclaim found.**

## 13. Ranked findings

| # | Finding | Classification |
|---|---|---|
| 1 | ET-065 Execution Record §3 undercounts pre-existing `docs/` entries (56 actual vs. 54 claimed); does not affect the substantive "no duplicate disclosure document" finding, which rests on the grep method and is independently reconfirmed correct | Informational |

No finding rises to Observation, Minor Nonconformance, Major Nonconformance, or Blocking Finding. Per this Repository's own precedent (IR-080 §14–15, applied again by IR-083 §17): an Observation is reserved for a finding resting on a judgment call warranting explicit future ratification; this finding requires no dedicated future governance action to close — a future cycle could optionally correct the sentence, but is not obligated to.

## 14. Final Decision

```
Approved
```

No Defect found across any of the ten independently re-verified checks (§4–§12). No Condition is opened. The single Informational finding (§13) does not, by this Repository's own established taxonomy, warrant `Approved with Observation` — it is a narrative-only count, already superseded in substance by the grep-based verification this review independently reproduced with a correct result.

## 15. Remediation determination

**Not required.** The Informational finding does not block ET-065 or require action before ET-065 is considered closed-eligible. A future cycle may, at its own discretion, correct the "54 pre-existing entries" sentence in the ET-065 Execution Record §3 to the independently-verified figure of 56; this is not obligatory and does not gate any release, requirement, or governance action. ET-065 does not itself require, and this review does not perform, any correction, `git reset`, `rebase`, `amend`, or history rewrite.

## 16. Release-readiness boundary

This review makes **no** release-readiness claim. `v0.3.0 remains not release-ready` — independently confirmed unchanged by ET-065 (§9, §11). This review does not authorize, and did not discover any unauthorized start of, RB-4 checksum work, RB-6 security review, RB-7 SBOM work, RB-9 Release Gate definition, RB-11 push/tag/GitHub Release, or RB-12 engineering work. RB-8's own discharge remains explicitly reserved to a future, separately authorized GOV reconciliation cycle — this review does not perform, and is not authorized to perform, that reconciliation.

## 17. What this review does not prove

This review does not prove: that Windows SmartScreen will or will not display any particular warning for a future v0.3.0 binary (no binary has been built or released under this cycle); that RB-8 should or will be recorded Discharged (a distinct, future GOV determination this review explicitly does not perform); that REQ-12214/REQ-12216 (the other two RB-10 constituents) are in any way advanced (unchanged, independently confirmed Standing); or that v0.3.0 is closer to release-ready in any Release-Gate sense beyond having one new, accurate disclosure document available for a future Release Notes/Declaration to incorporate.

## 18. Final Git state

```
HEAD:   d3df094c023733eb9541823dd02a0742f6a3b55d (unchanged throughout this review)
Branch: main
Status (pre-IR-086 write): ?? wheelhouse/  only
Staged: none
Unstaged tracked: none
git diff --check: clean, exit 0
```

Only `tasks/IR-086-organization-independent-review-of-et-065-unsigned-binary-and-windows-smartscreen-disclosure.md` is added by this review. No Requirements Catalog, Traceability Matrix, ET-065 document, IR-085, production code, test, ADR, RCR, other sealed ET/IR/GOV record, or `pyproject.toml` is modified. `wheelhouse/` remains untracked and untouched. This file is left **unstaged**; no `git add`, `commit`, `push`, or `tag` was performed by this review, consistent with the governing instruction's default no-commit posture.

## Traceability

IR-086 (this record — organization-independent); reviews **ET-065** (Work Order and Execution Record, commit `d3df094c023733eb9541823dd02a0742f6a3b55d`, unmodified by this review) and `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`; IR-085 (session-level review of ET-065, unmodified, treated as input not authority); **RCR-007** (Approved, unmodified) REQ-12217; **ADR-0012** (Accepted, unmodified) D5; **IR-058** §23 (unmodified) RB-8 original definition; **GOV-018** (unmodified, commit `c3ec80a4c3dc91e34ec7fb0c337be4722e259db6`) and **IR-084** (unmodified, commit `28669f8c2e29645aa6e8b5677d54105b24f68edd`) — both independently reconfirmed unmodified by ET-065 or this review; Requirements Catalog `spec/04-requirements-catalog.md` (DOC-004 v1.20.0) and Traceability Matrix `spec/governance/traceability-matrix.md` (**unmodified by ET-065 or this review**); RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, RB-12, code signing, checksum publication, SBOM, Release Gate, push, tag, GitHub Release, RB-8 formal discharge (**not started, not authorized, out of scope of this review**).
