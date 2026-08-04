# ET-065 - Unsigned Binary and Windows SmartScreen Disclosure (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own governing instruction is the authorization source: it names the exact Requirement (REQ-12217), the exact Release Blocker (RB-8), the exact deliverable (one new user disclosure document), an explicit authorized-file list, and an explicit Prohibited/Non-goals list. Not a Repository-resident artifact. |
| Date | 2026-08-04 |
| Identifier | **ET-065** — `ls tasks/ET-065*` returned no hit before this file was created; unclaimed. Highest prior ET is ET-064 (`tasks/ET-064-requirements-catalog-version-guard-test-remediation-work-order.md`). |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | User-issued instruction, this session, to author the REQ-12217 / RB-8 unsigned-binary and Windows SmartScreen user disclosure that RB-8 (`tasks/IR-058-gov-010-independent-governance-closure-review.md` §23) records Standing, and that `tasks/GOV-018-...-execution-record.md` §7 and `tasks/IR-084-...md` §9 (both independently re-confirmed this session) most recently re-confirmed does not yet exist. |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `28669f8c2e29645aa6e8b5677d54105b24f68edd` (subject `docs(ir-084): independently review GOV-018 reconciliation`); parent `c3ec80a4c3dc91e34ec7fb0c337be4722e259db6` (GOV-018 commit); `origin/main` `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 40 / behind 0; tags `v0.1.0`, `v0.2.0` only, no unexpected tag; `git status --short` = `?? wheelhouse/` only; staged files: none; unstaged tracked files: none; untracked files: pre-existing `wheelhouse/*.whl` only; `git diff --check` clean, exit 0. No unsafely-attributable tracked modification found; no Stop Condition triggered by the baseline itself. |
| Type | **Documentation only.** No production code, no test file, no Requirements Catalog / Traceability Matrix / ADR / RCR / GOV-018 / IR-084 / any sealed ET-IR-GOV change, no code signing, no checksum, no SBOM, no security review, no Release Gate, no push, no tag, no GitHub Release. |

## 2. Objective

Author exactly one new user-facing disclosure document satisfying REQ-12217's literal text in full — that the v0.3.0 binary is unsigned and that Windows SmartScreen may warn on first run, without claiming the binary is signed or has acquired SmartScreen reputation — plus this Work Order, its Execution Record, and one session-level review record, consistent with this Repository's own established ET-cycle two-tier review convention (ET-061 → IR-068; ET-061-R1 → IR-071; ET-062 → IR-074; ET-063 → IR-078; ET-064 → IR-082).

**Nothing else.**

## 3. Non-goals

This cycle does **not**:

- Implement, plan, or schedule code signing.
- Generate, publish, or reference a real SHA-256 checksum (RB-4 / REQ-12214).
- Perform or claim an offline security/dependency review (RB-6 / REQ-12216).
- Produce an SBOM (RB-7).
- Define or discharge the v0.3.0 Release Gate (RB-9).
- Reconcile or discharge RB-10 (the REQ-12214/12216/12217 aggregate).
- Perform any RB-12 engineering work.
- Reconcile RB-8's own governance discharge (that determination is reserved to a future GOV cycle, not this ET cycle — see §6 below).
- Create an installer, push a commit, create a tag, or create/modify a GitHub Release.

## 4. Authorization boundary — authorized files

1. `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` (new)
2. `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md` (this file)
3. `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-execution-record.md` (new)
4. `tasks/IR-085-et-065-unsigned-binary-and-windows-smartscreen-disclosure-session-level-review.md` (new)

**Forbidden**: `desktop_app/**`, `war_pro/**`, any file under `tests/**`, `evidence/**`, `decision/**`, `committee/**`, `reports/**`, `desktop_app.spec`, `adr/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `spec/governance/**` generally, `pyproject.toml`, `requirements-et026.txt`, `wheelhouse/**`, any Security/SBOM/Release Candidate/checksum/signing/version-bump/push/tag/GitHub Release artifact, README.md, and every pre-existing committed ET/IR/GOV/RCR/ADR document — explicitly including RCR-007, ADR-0012, `tasks/GOV-018-...`, `tasks/IR-084-...`, IR-058, and every other sealed record read for this cycle — all read-only inputs, must not be edited. No `git reset`, `rebase`, `amend`, or history rewrite of any kind is authorized.

## 5. Requirement traceability

**REQ-12217** (`tasks/RCR-007-windows-desktop-mvp-authorization.md`, line 45, independently re-read this session, verbatim):

> "The v0.3.0 Release Notes/Declaration SHALL disclose that the binary is unsigned and that Windows SmartScreen may warn on first run; neither document SHALL claim the binary is signed or has acquired SmartScreen reputation."

Independently confirmed: REQ-12217 requires **disclosure only** — it does not require, authorize, or reference code signing, a checksum, a security review, or an SBOM. Those are separately named by REQ-12214 (RCR-007 line 42), REQ-12216 (line 44), and by RB-6/RB-7 respectively — distinct Requirements/Blockers this cycle does not touch.

Current recorded status (independently re-read this session in `spec/04-requirements-catalog.md` Constraints bullet and `spec/governance/traceability-matrix.md`, both last modified by GOV-018 and independently re-confirmed unmodified by IR-084): **REQ-12217 — Not implemented.**

## 6. RB-8 relationship

**RB-8** (`tasks/IR-058-gov-010-independent-governance-closure-review.md` §23, independently re-read this session, verbatim):

> `RB-8 | Unsigned-binary / SmartScreen user disclosure | Standing — no document exists`

Independently re-confirmed Standing, most recently by `tasks/GOV-018-...-execution-record.md` §7 ("REQ-12217 ... Not implemented — no disclosure document exists in `docs/` or elsewhere; `RB-8` independently confirmed Standing") and by `tasks/IR-084-...md` §9 (same finding, organization-independently re-verified). Neither GOV-018 nor IR-084 began, authorized, or claimed to begin RB-8 disclosure authoring — both explicitly disclaim it (GOV-018 Execution Record §18; IR-084 §18).

This Work Order authorizes exactly that disclosure authoring. **This cycle does not itself discharge RB-8.** Whether RB-8 may be recorded Discharged, following this document's creation, is a governance determination reserved to a future GOV reconciliation cycle (consistent with how GOV-016 discharged RB-5 only after ET-063's engineering evidence existed, in a separate, later GOV cycle) — not asserted, claimed, or performed by this ET cycle or its Execution Record.

## 7. Existing-document search (performed before drafting, to avoid a second source of truth)

```
grep -rli "smartscreen\|unsigned" --include="*.md" . | grep -v "^\./tasks/"
```

Result: `adr/ADR-0012-windows-desktop-mvp-architecture.md`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` only — all three are governance/architecture records that *reference* the unsigned-binary/SmartScreen topic, none is itself a user-facing disclosure document.

```
ls docs/
```

Independently reviewed in full (54 entries): no `war-pro-v0.3.0-*.md` file of any kind exists; no file name or content matches a disclosure of this kind. `docs/war-pro-v0.2.0-release-declaration.md` and `docs/war-pro-v0.2.0-release-notes.md` exist for the prior release but concern the Knowledge Repository capability, not the Desktop MVP or code signing.

**Finding: no existing document of this kind exists anywhere in the Repository. No duplicate/second-source-of-truth risk. Proceeding is warranted.**

## 8. Disclosure acceptance criteria

The new document must:

1. Fully cover REQ-12217's literal text (binary unsigned; SmartScreen may warn on first run; no claim of signing or acquired SmartScreen reputation).
2. Not encourage or instruct any unsafe bypass of a security warning.
3. Not claim any SHA-256 checksum currently exists for v0.3.0.
4. Not claim code signing, an offline security review, or an SBOM has been completed.
5. Not claim RB-8 has been formally discharged by this document alone.
6. Not contain any release-readiness overclaim for v0.3.0.
7. Not modify the Requirements Catalog or Traceability Matrix.
8. Cite no support/contact channel that is not independently verifiable from this Repository's own state (e.g. `git remote -v`).

## 9. Safety constraints (explicit prohibitions carried from the governing instruction)

The document must **not**:

- Claim Windows will display one fixed, specific SmartScreen screen.
- Claim clicking "Run anyway" (or equivalent) is safe.
- Recommend disabling SmartScreen, Microsoft Defender, or any other protection, in whole or in part.
- Describe or suggest any method for bypassing an organization's own security policy.
- Fabricate a Microsoft certification, code-signing status, publisher name, download URL, or checksum value.
- Claim the binary has passed a full security audit.
- Claim an SBOM has been built for the binary.
- Claim v0.3.0 has been formally released.
- Cite a nonexistent support channel, email address, or contact point.
- Describe an unsigned-binary warning as an ignorable, irrelevant, or purely cosmetic message.

## 10. Validation commands

```
git status --short
git diff --check
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m pip check
```

Plus manual, disclosed verification (this Repository has no automated documentation-content test suite):

```
grep -n "https://\|http://" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
grep -in "checksum\|sha-256\|sha256" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
grep -in "signed\|signature\|certificate\|publisher" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
```
— to independently re-confirm every URL, checksum reference, and signing reference in the drafted document is either (a) a real, independently-verified fact about the current Repository state (e.g. the actual `git remote -v` GitHub URL), or (b) an explicit, disclosed statement that the item does not yet exist — never a fabricated value.

## 11. Stop Conditions

Stop immediately, without proceeding, if any of the following is found:

- REQ-12217 or RB-8 cannot be confirmed from an authoritative Repository document.
- An equivalent, authoritative disclosure document is found already to exist.
- Completing this document would require modifying the Requirements Catalog or Traceability Matrix.
- Completing this document would require modifying production code or tests.
- Completing this document would require introducing code signing or generating a checksum.
- Completing this document would require modifying any sealed ET/IR/GOV/ADR/RCR record.
- A source, URL, or verification claim cannot be stated without fabrication.
- Full regression shows a new failure not present in the baseline.
- An unsafely-attributable tracked modification is found in the working tree.
- Rewriting Git history would be required.

None of these conditions was found during this Work Order's own preparation (§1, §7).

## 12. Release-readiness boundary

This cycle makes **no** release-readiness claim. It does not introduce code signing. It does not discharge RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, or RB-12. It does not itself discharge RB-8 — that remains a future governance determination. `v0.3.0 remains not release-ready`, unchanged by this cycle.

## 13. Definition of Done

1. Repository baseline independently re-acquired and reported (§1) — done.
2. REQ-12217 and RB-8 independently re-read from their authoritative sources and quoted verbatim (§5–§6) — done.
3. Existing-document search performed and disclosed, confirming no duplicate exists (§7) — done.
4. `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` authored, meeting every acceptance criterion (§8) and violating none of the safety constraints (§9).
5. Full regression run and shows the identical passed/skipped/warning count as the baseline, with zero new failures.
6. `pip check` and `git diff --check` both clean.
7. Only the four files named in §4 are touched; `wheelhouse/` remains untracked and untouched; every other file in the Repository byte-identical to HEAD after this work.
8. A session-level review (`tasks/IR-085-...md`) independently checks the document against REQ-12217, checks for overclaim, checks for encouragement of unsafe bypass, checks for fabricated checksum/URL/publisher/signing claims, checks RB-8 is not misrepresented as discharged, checks for release-readiness overclaim, checks the authorized-file boundary was respected, and checks terminology consistency with the Repository.
9. No release-readiness claim made anywhere in the new documents.
10. At most one local commit, containing only the four files named in §4, subject `docs(et-065): add unsigned binary and SmartScreen disclosure`. No push, no tag, no reset, no rebase, no amend; `wheelhouse/` not staged.

## Traceability

ET-065 (this Work Order); trigger: user-issued instruction, this session, independently re-derived; **RCR-007** (Approved, unmodified) REQ-12217; **ADR-0012** (Accepted, unmodified) D5; **IR-058** §23 (unmodified) RB-8 original definition; **GOV-018** (unmodified, commit `c3ec80a4c3dc91e34ec7fb0c337be4722e259db6`) and **IR-084** (unmodified, commit `28669f8c2e29645aa6e8b5677d54105b24f68edd`) — both independently re-confirming REQ-12217 Not implemented / RB-8 Standing as of 2026-08-03/2026-08-04; Requirements Catalog `spec/04-requirements-catalog.md` and Traceability Matrix `spec/governance/traceability-matrix.md` (both **unmodified by this cycle**); RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, RB-12, code signing, checksum publication, SBOM, Release Gate, push, tag, GitHub Release (**not started, not authorized, out of scope**).
