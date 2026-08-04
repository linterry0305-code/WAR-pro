# IR-085 - ET-065 Unsigned Binary and Windows SmartScreen Disclosure (Session-Level Review)

| Field | Value |
|---|---|
| Reviews | ET-065 Work Order, ET-065 Execution Record, `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` |
| Date | 2026-08-04 |
| Independence | **Session-level, explicitly not organization-independent.** This session both authored ET-065 and performs this review; it is disclosed as such and does not substitute for an organization-independent review, matching this Repository's own established two-tier pattern (e.g. IR-068 for ET-061, IR-071 for ET-061-R1, IR-074 for ET-062, IR-078 for ET-063, IR-082 for ET-064). |

## 1. Scope of this review

Independently check, before this cycle is committed, the eight questions the governing instruction itself specified: (1) does the document faithfully satisfy REQ-12217; (2) does it overstate binary safety; (3) does it encourage disabling or bypassing security protection; (4) does it fabricate a checksum, URL, publisher, or signing status; (5) does it wrongly claim RB-8 is formally discharged; (6) is there a release-readiness overclaim; (7) was any file outside the authorized boundary modified; (8) is terminology consistent with the Repository's own established usage.

## 2. Q1 — Does the document faithfully satisfy REQ-12217?

Re-read REQ-12217's verbatim text (RCR-007 line 45) against the drafted document section by section:

- "disclose that the binary is unsigned" → §3 "Known Facts," first bullet, states this directly and unconditionally.
- "Windows SmartScreen may warn on first run" → §3, second bullet, states this using "may," not "will" — correctly non-deterministic, matching REQ-12217's own qualified phrasing.
- "neither document SHALL claim the binary is signed or has acquired SmartScreen reputation" → §3 fourth bullet and §5 both explicitly disclaim any signing or reputation claim; independently grepped (Execution Record §6) for "signed/signature/certificate/publisher," confirming every occurrence is a disclaimer, not an assertion.

**No Defect.** The document's own §8 table additionally cross-maps the requirement text to its current Catalog/Matrix status, so a reader can verify the mapping without trusting this review's summary alone.

## 3. Q2 — Does it overstate binary safety?

Re-read §3 and §5 specifically for any absolute safety claim. Found: the document explicitly states the reverse of overclaiming — "no warning appearing, or a warning being dismissed, does not mean the binary has been confirmed safe" (§3, fourth bullet) — and separately states a SmartScreen warning is not itself a malware verdict. Both directions are disclosed; neither is asserted as a safety guarantee. §5 explicitly lists "Does not state that clicking 'Run anyway' ... is safe" as a non-claim.

**No Defect.**

## 4. Q3 — Does it encourage disabling or bypassing security protection?

Searched the full document text for any instruction to turn off, disable, or work around SmartScreen, Defender, or an organizational policy. Found none. §4 item 5 and §5 both contain explicit negative statements ("does not recommend... disabling," "does not describe any way to bypass an organization's own security policy") rather than mere silence on the topic, satisfying the governing instruction's explicit prohibition more strongly than omission alone would.

**No Defect.**

## 5. Q4 — Does it fabricate a checksum, URL, publisher, or signing status?

Independently re-ran the three greps from Execution Record §6 directly against the committed file content (not from the Execution Record's own summary):

- The single URL present (`https://github.com/linterry0305-code/WAR-pro/issues`) was independently cross-checked against this session's own `git remote -v` output (`https://github.com/linterry0305-code/WAR-pro.git`) — genuine, not invented.
- No checksum value (hex string or otherwise) appears anywhere; every checksum-related sentence states one does not yet exist.
- No certificate, publisher name, or signing status is asserted as existing; every occurrence states the binary is unsigned and has no such artifact.

**No Defect.**

## 6. Q5 — Does it wrongly claim RB-8 is formally discharged?

Searched §6 ("Scope Boundary") and the Traceability section specifically. Found an explicit statement: "Whether Release Blocker RB-8 itself may be recorded Discharged is a governance determination reserved to a future GOV reconciliation cycle... This document is the disclosure artifact that reconciliation would evaluate; it is not itself that determination." The ET-065 Execution Record §13 repeats this boundary. Neither document states or implies RB-8 is Discharged.

**No Defect.**

## 7. Q6 — Is there a release-readiness overclaim?

Re-read the disclosure document, the Work Order, and the Execution Record in full for any statement that v0.3.0 is ready, complete, or release-eligible. Found the opposite in all three: the disclosure document §6 states "v0.3.0 remains not release-ready" (quoting the Traceability Matrix's own current text) and lists seven still-standing Release Blockers by name; the Execution Record §13 repeats the same boundary and additionally states REQ-12217's Catalog status is left unchanged (Not implemented) by this cycle, pending a future, separately authorized reconciliation.

**No Defect.**

## 8. Q7 — Was any file outside the authorized boundary modified?

```
git status --short
```
(re-run independently within this review, before commit) →
```
?? docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
?? tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md
?? tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-execution-record.md
?? tasks/IR-085-et-065-unsigned-binary-and-windows-smartscreen-disclosure-session-level-review.md
?? wheelhouse/ (pre-existing, untouched)
```
Exactly the four files the Work Order §4 authorized, plus the pre-existing untracked `wheelhouse/`. No Catalog, Matrix, ADR, RCR, `desktop_app/**`, `war_pro/**`, test file, `pyproject.toml`, README, or sealed ET/IR/GOV document appears as modified or added.

**No Defect.**

## 9. Q8 — Is terminology consistent with the Repository's own established usage?

Cross-checked the disclosure document's identifiers and phrasing against their authoritative sources: "REQ-12217," "RB-8," "RCR-007," "ADR-0012 D5," "IR-058 §23," "GOV-018," "IR-084" are all cited with the exact identifiers and, where quoted, the exact verbatim text used by those source documents (independently re-read in Execution Record §2). The phrase "not release-ready" is quoted from the Traceability Matrix's own current wording rather than paraphrased. No new, competing terminology (e.g. an invented blocker name or requirement paraphrase that could be mistaken for an official identifier) was introduced.

**No Defect.**

## 10. Result

| # | Question | Finding |
|---|---|---|
| 1 | Faithfully satisfies REQ-12217? | No Defect |
| 2 | Overstates binary safety? | No Defect |
| 3 | Encourages disabling/bypassing protection? | No Defect |
| 4 | Fabricates checksum/URL/publisher/signing status? | No Defect |
| 5 | Wrongly claims RB-8 formally discharged? | No Defect |
| 6 | Release-readiness overclaim? | No Defect |
| 7 | Out-of-scope files touched? | No Defect |
| 8 | Terminology consistent with Repository usage? | No Defect |

**No blocking finding. ET-065 does not require correction before being committed.**

## 11. Independently rerun validation

```
.venv\Scripts\python.exe -m pytest -q
```
`557 passed, 7 skipped, 2 warnings, 0 failed` — identical to the pre-cycle baseline.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0.

## 12. Decision

```
Approved
```

## Traceability

IR-085 (this record); reviews **ET-065** (Work Order and Execution Record, this cycle) and `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`; **RCR-007** (unmodified) REQ-12217; **ADR-0012** (unmodified) D5; **IR-058** §23 (unmodified) RB-8 original definition; **GOV-018** (unmodified) and **IR-084** (unmodified) — both cited, neither touched; Requirements Catalog and Traceability Matrix (**unmodified by ET-065 or this review**); an organization-independent review of ET-065 (**recommended per this Repository's own standing practice, not commissioned by this session**).
