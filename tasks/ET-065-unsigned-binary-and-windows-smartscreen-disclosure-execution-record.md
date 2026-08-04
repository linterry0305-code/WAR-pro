# ET-065 - Unsigned Binary and Windows SmartScreen Disclosure (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md` |
| Date | 2026-08-04 |
| Baseline | HEAD `28669f8c2e29645aa6e8b5677d54105b24f68edd` (IR-084) |
| Type | Documentation-only, new-document authoring |
| Does **not** discharge | RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, RB-12; does not itself discharge RB-8 (reserved to a future GOV cycle) |

## 1. Repository baseline — independently re-acquired

| Check | Observed |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (before this cycle's writes) | `28669f8c2e29645aa6e8b5677d54105b24f68edd` |
| HEAD subject | `docs(ir-084): independently review GOV-018 reconciliation` |
| HEAD parent | `c3ec80a4c3dc91e34ec7fb0c337be4722e259db6` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 40 / 0 |
| Tags | `v0.1.0`, `v0.2.0` — no unexpected tag |
| `git status --short` (before writes) | `?? wheelhouse/` only |
| Staged files | None |
| Unstaged tracked files | None |
| Untracked files | Pre-existing `wheelhouse/*.whl` files only |
| `git diff --check` | Clean, exit 0 |
| `git diff --cached --check` | Clean, exit 0 |

**No unsafely-attributable tracked modification found. No Stop Condition triggered.**

## 2. REQ-12217 and RB-8 — independently reconstructed this session

- **RCR-007** (`tasks/RCR-007-windows-desktop-mvp-authorization.md`, line 45): REQ-12217 = "The v0.3.0 Release Notes/Declaration SHALL disclose that the binary is unsigned and that Windows SmartScreen may warn on first run; neither document SHALL claim the binary is signed or has acquired SmartScreen reputation." Confirmed a **disclosure-only** requirement — no code-signing implementation is required or authorized by this text.
- **ADR-0012** (`adr/ADR-0012-windows-desktop-mvp-architecture.md`) D5: independently re-read in full — states the same disclosure obligations (unsigned status, SmartScreen may warn, no claim of signing/reputation) plus two items outside REQ-12217 itself (checksum publication, Windows 11 smoke test / offline security scan), which are REQ-12214/REQ-12215/REQ-12216 and out of this cycle's scope.
- **IR-058** §23 (`tasks/IR-058-gov-010-independent-governance-closure-review.md`): RB-8 = "Unsigned-binary / SmartScreen user disclosure — Standing — no document exists," recorded 2026-07-29.
- **GOV-018** Execution Record §7 (`tasks/GOV-018-...-execution-record.md`, commit `c3ec80a4c3dc91e34ec7fb0c337be4722e259db6`): independently re-read — "REQ-12217 (unsigned-binary/SmartScreen disclosure) | Not implemented — no disclosure document exists in `docs/` or elsewhere; `RB-8` independently confirmed Standing," dated 2026-08-03.
- **IR-084** §9 (`tasks/IR-084-...md`, commit `28669f8c2e29645aa6e8b5677d54105b24f68edd`): independently re-derives the identical finding, organization-independently, dated 2026-08-04 — the most recent authoritative confirmation available before this cycle.

**Independently confirmed, from primary current-live document text: REQ-12217 is Not implemented; RB-8 is Standing; no disclosure document existed anywhere in the Repository prior to this cycle.**

## 3. Existing-document search (independently re-run this session)

```
grep -rli "smartscreen\|unsigned" --include="*.md" . | grep -v "^\./tasks/"
```
Result: `adr/ADR-0012-windows-desktop-mvp-architecture.md`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` — three governance/architecture records that *reference* the topic, none itself a disclosure document.

```
ls docs/
```
54 pre-existing entries independently reviewed; no `war-pro-v0.3.0-*` file of any kind found.

**Finding: no duplicate or equivalent authoritative disclosure document exists. Proceeding was warranted; no second source of truth created.**

## 4. Naming convention determination

Existing `docs/` release-scoped files follow the pattern `war-pro-v<version>-<purpose>.md` (`war-pro-v0.2.0-release-declaration.md`, `war-pro-v0.2.0-release-notes.md`, `war-pro-v1.0-release-notes.md`, etc.). The path suggested by the governing instruction, `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`, matches this convention exactly and was used unchanged. No competing convention was found.

## 5. Document produced

`docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` — a new, standalone user-facing safety disclosure covering: known facts (binary unsigned, SmartScreen may warn, a warning is not a malware verdict, absence of a warning is not a safety verdict); user safety guidance (official-source-only acquisition, rejecting unsolicited-channel copies, canceling when source is unconfirmed, SmartScreen appearance variability, no recommendation to disable protections, no bypass-of-organizational-policy guidance, checksum-not-yet-published disclosure, and explicit non-substitution for the security review/SBOM/Release Gate); an explicit non-claims list; an explicit scope boundary; a support/reporting channel derived only from this Repository's own verified `git remote -v` output; and a REQ-12217/RB-8 traceability table.

## 6. Safety-boundary verification (independently re-run this session, post-draft)

```
grep -n "https://\|http://" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
```
One match: `https://github.com/linterry0305-code/WAR-pro/issues` — independently cross-checked against `git remote -v`'s own `origin` URL (`https://github.com/linterry0305-code/WAR-pro.git`); the Issues path is GitHub's own standard per-repository feature, not a fabricated endpoint.

```
grep -in "checksum\|sha-256\|sha256" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
```
Five matches, independently re-read: every one either names the document itself as *not* a checksum, or explicitly states no checksum currently exists / none is fabricated. No numeric or hex checksum value appears anywhere.

```
grep -in "signed\|signature\|certificate\|publisher" docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
```
Eight matches, independently re-read: every one states the binary is unsigned / has no certificate or publisher identity, or explicitly disclaims asserting one. No signing status, certificate, or publisher name is fabricated or implied to exist.

**Finding: no fabricated URL, checksum, signature, certificate, or publisher claim present.**

## 7. Requirements Catalog / Traceability Matrix independence check

```
git diff --name-only
```
(re-run independently, before commit) → `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` and `tasks/ET-065-...-work-order.md` only, as untracked additions; no modification to any tracked file. `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` do not appear in `git status --short` at all.

**Finding: neither authoritative registry was touched.**

## 8. Full regression result

```
.venv\Scripts\python.exe -m pytest -q
```
`557 passed, 7 skipped, 2 warnings, 0 failed` — identical to the pre-edit baseline (§1, re-run independently before any file was written). **No new failure introduced. No skip/xfail added.**

## 9. `pip check`

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

## 10. `git diff --check`

Clean, exit 0.

## 11. Files changed

| File | Action |
|---|---|
| `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` | Created |
| `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md` | Created |
| `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-execution-record.md` | Created (this file) |
| `tasks/IR-085-et-065-unsigned-binary-and-windows-smartscreen-disclosure-session-level-review.md` | Created (next step, not yet written at this point in the record) |

No `desktop_app/**`, `war_pro/**`, test file, ADR, RCR, `pyproject.toml`, Requirements Catalog, Traceability Matrix, GOV-018, IR-084, or any other sealed ET/IR/GOV document appears in `git status --short`. `wheelhouse/` remains untracked and untouched.

## 12. Work Order / Execution Record summary

Work Order authorized four files only (disclosure document, Work Order, Execution Record, session-level review IR); no other file touched. All acceptance criteria (Work Order §8) and safety constraints (Work Order §9) independently verified met by this record's §5–§7 above. No Stop Condition (Work Order §11) was triggered.

## 13. Release-readiness boundary

This cycle makes **no** release-readiness claim. `v0.3.0 remains not release-ready` — this cycle does not alter that recorded state in `spec/governance/traceability-matrix.md`, which it does not touch. This cycle does not discharge RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, or RB-12, does not begin code-signing work, does not generate or publish a checksum, and does not itself discharge RB-8 — RB-8's discharge remains a determination reserved to a future GOV reconciliation cycle. No REQ-12217 status change is made in the Requirements Catalog by this cycle; the Requirement's status remains Not implemented there until a future, separately authorized GOV cycle reconciles this new evidence into the Catalog/Matrix.

## 14. Final Git state (pre-commit, before IR-085 is written)

```
git status --short
?? docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md
?? tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md
?? tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-execution-record.md
?? wheelhouse/ (pre-existing, untouched)
```

## 15. Final status

```
Complete, pending session-level review (IR-085) before commit
```

## Traceability

ET-065 (this record); ET-065 Work Order (Authorized, unedited); trigger: user-issued instruction, independently re-derived this session; **RCR-007** (Approved, unmodified) REQ-12217; **ADR-0012** (Accepted, unmodified) D5; **IR-058** §23 (unmodified) RB-8 original definition; **GOV-018** (unmodified, commit `c3ec80a4c3dc91e34ec7fb0c337be4722e259db6`); **IR-084** (unmodified, commit `28669f8c2e29645aa6e8b5677d54105b24f68edd`); `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (both **unmodified by this cycle**); RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, RB-12, code signing, checksum publication, SBOM, Release Gate, push, tag, GitHub Release, RB-8 formal discharge (**not started, not authorized, out of scope**); a session-level review of this ET-065 cycle (**IR-085, next step**); an organization-independent review of this ET-065 cycle (**recommended, not performed here, per this Repository's own two-tier convention**).
