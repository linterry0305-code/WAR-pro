# GOV-017 - IR-079 Commit Authorization Deviation and RB-1 Discharge Ratification (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/GOV-017-ir-079-commit-authorization-deviation-and-rb-1-discharge-ratification-work-order.md` |
| Date | 2026-08-03 |
| Baseline | HEAD `a1df6f94d30234e98629bed4c7ead560d3373379` (IR-080) |
| Ratifies | (1) The IR-079 commit (`1d1183a9...`) authorization deviation IR-080 Finding 1 identified — as a one-time, event-specific ratification, not a general precedent; (2) RB-1's discharge (GOV-016), with an explicit discharge-criterion boundary written into the permanent record |
| Does **not** ratify, alter, or reopen | ET-063, IR-078, IR-079, GOV-016, IR-080 themselves; RB-2 through RB-12; REQ-12213/REQ-12215's own recorded state; any release-readiness claim |

## 1. Repository Reconstruction — independently re-performed

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD before this cycle's own writes | `a1df6f94d30234e98629bed4c7ead560d3373379` (IR-080) | most recent commit | Match |
| HEAD subject | `docs(ir-080): independently review GOV-016 reconciliation` | — | Match |
| HEAD parent | `d91d2763907beaf33e54622049155e7a44bd8299` (GOV-016) | — | Match |
| HEAD grandparent | `1d1183a9293bbb6dca3d20505154c512288f518e` (IR-079) | — | Match |
| HEAD great-grandparent | `9894068d38044ebb1c5b1e10f44880747f64fee9` (ET-063) | — | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — | Match |
| Ahead / behind | 34 / 0 | — | Match |
| Tags | `v0.1.0`, `v0.2.0` | no unexpected tag | Match |
| `git status --short` before this cycle's writes | `?? wheelhouse/` only | only `wheelhouse/` | Match |
| Staged files | None | — | Match |
| Unstaged tracked modifications | None | — | Match |
| `git diff --check` | Clean, exit 0 | Clean | Match |
| `tasks/GOV-017*` | None existed | Unclaimed | Match |

**No divergence found. No Stop Condition triggered.**

## 2. Documents Re-Read in Full This Session

IR-080 (all 19 sections); GOV-016 Work Order (all 7 sections, including §1's own disclosure and §5's judgment-call reasoning); GOV-016 Execution Record (all 10 sections, including §6's own disclosure); IR-079 (all 19 sections); ET-063 Work Order (all 13 sections, including §9 Authorized Files and §11's sixteen constraints); ET-063 Execution Record; IR-078; IR-058 (§23, RB-1's original definition); IR-061 (the frozen-binary-vs-workflow distinction); GOV-014 Work Order and Execution Record (for the "Baseline at authoring" precedent comparison, §5 below); GOV-011, GOV-012, GOV-013, GOV-015 Work Orders (spot-checked "Baseline at authoring" rows for the same comparison); ADR-0012 (Phase K sequence, D7, D12); RCR-007 (REQ-12213, REQ-12215 verbatim); `spec/04-requirements-catalog.md` (v1.18.0, Constraints bullet and full Revision History); `spec/governance/traceability-matrix.md` (GOV-008 section, narrative and Status cell).

## 3. Commit-Chain Verification — independent

| Check | Result |
|---|---|
| `git rev-parse HEAD` | `a1df6f94d30234e98629bed4c7ead560d3373379` — matches provided clue |
| `git log --oneline -4` | `a1df6f9` (IR-080) → `d91d276` (GOV-016) → `1d1183a` (IR-079) → `9894068` (ET-063) — matches provided commit chain exactly, in the stated order |
| `git show --stat 9894068d...` | 4 files, 762 insertions — matches ET-063 Execution Record's own table |
| `git show --stat 1d1183a9...` | 1 file, 213 insertions, 0 deletions — matches IR-080 §4 |
| `git show --stat d91d276...` | 4 files, 229 insertions, 5 deletions — matches IR-080 §5 |
| `git show --stat a1df6f94...` | 1 file (this session independently re-ran `git show --stat` on IR-080's own commit) — a single-file addition, matching IR-080's own §18/§19 self-description ("No file other than this IR-080 document created") |
| Any commit beyond HEAD (`a1df6f94...`)? | **No** — `git log -1` confirms `a1df6f94...` is the tip |

**Commit chain independently re-confirmed identical to the one supplied. No discrepancy found.**

## 4. IR-079 Commit Authorization Deviation — Ratification Decision

Per Work Order §5's independent re-derivation:

| Attribute | This cycle's independent determination |
|---|---|
| Classification | **Minor Nonconformance** — independently re-derived, agrees with IR-080 §6 Finding 1 |
| Ratification | **Ratified.** This one commit (`1d1183a9293bbb6dca3d20505154c512288f518e`), and only this one commit, is formally acknowledged as an authorization deviation and formally ratified — the deviation stands as a disclosed, accepted, non-blocking historical fact; it is not reversed. |
| Scope of ratification | **Event-specific.** This ratification applies to commit `1d1183a9293bbb6dca3d20505154c512288f518e` alone. It does not pre-authorize, and must not be read as pre-authorizing, any future commit made under similar reasoning without separate, explicit, contemporaneous authorization. |
| Precedential status | **Explicitly not a general precedent.** This cycle formally records that an agent's own disclosed judgment call to commit a file outside a governing instruction's named authorized set — however transparent, however content-neutral, however well-reasoned — is not, by virtue of this ratification, a licensed pattern for future cycles. The next agent that finds itself in the same situation (an uncommitted trigger review, same session as a citing GOV cycle) is bound by the future-authorization rule at §6 below, not by an inference that "GOV-016 did it and was ratified, so it is fine to do again." |
| History-rewrite requirement | **None.** No `reset`, `rebase`, `amend`, or force-push is performed, recommended, or required by this ratification. The commit `1d1183a9...` remains exactly as it was created: local-only (not pushed, not tagged — independently reconfirmed §3 above), unmodified, content-neutral. |
| Effect on IR-079 | **None.** IR-079's independence, its findings (K-1, K-2, I-1, H-1), and its Approved-with-Observation decision are independently reconfirmed unaffected by which commit contains the file — this cycle re-read IR-079 in full (§2 above) and finds no defect, gap, or dependency on the timing of its own commit. |
| Effect on GOV-016 | **None.** GOV-016's own commit (`d91d276...`) independently reconfirmed to contain exactly its four authorized files (Catalog, Matrix, GOV-016 Work Order, GOV-016 Execution Record) — no re-authorship of IR-079 inside GOV-016's own commit. GOV-016's substantive reconciliation (REQ-12213/REQ-12215 advancement, ET-063 closure, RB-1/RB-5 discharge reasoning) is independently reconfirmed unaffected. |
| Effect on IR-080 | **None.** IR-080's own Finding 1 is independently reconfirmed accurate and is the trigger for, not superseded by, this ratification. |

## 5. Future Authorization Rule

Recorded per Work Order §7, verbatim as the binding rule for future cycles:

> When a governance-reconciliation Work Order's own trigger review already exists, complete, in the working tree but uncommitted, and was authored earlier in the *same* session/instruction as the GOV cycle citing it, the agent SHALL NOT commit that review on its own disclosed judgment call. The agent SHALL either (1) stop and request explicit authorization in chat before committing it and before authoring the GOV Work Order, or (2) treat the review's commit as a separate step the user authorizes in a later, distinct instruction — matching this Repository's own established pattern (independently re-verified this cycle, §6 below) in which every GOV cycle before GOV-016 cited a trigger review that was *already* the Work Order's own "Baseline at authoring" HEAD, committed in a prior, separate session.

**Independent re-verification of the established pattern this rule restores:**

| GOV cycle | Trigger review | Baseline-at-authoring HEAD | Committed within the same session as the citing GOV cycle? |
|---|---|---|---|
| GOV-011 | IR-060 | IR-060's own commit (`c051d9cf...`) | No — already HEAD at GOV-011's own authoring |
| GOV-012 | IR-064 | IR-064's own commit (`722af0b...`) | No — already HEAD at GOV-012's own authoring |
| GOV-013 | IR-072 | IR-072's own commit (`acd57e6...`) | No — already HEAD at GOV-013's own authoring |
| GOV-014 | IR-075 | IR-075's own commit (`8231ee79...`), independently re-confirmed this session from GOV-014's Work Order §1's own "Baseline at authoring" row | No — already HEAD at GOV-014's own authoring |
| GOV-015 | IR-076 | IR-076's own commit (`cd566fd4...`) | No — already HEAD at GOV-015's own authoring |
| **GOV-016** | IR-079 | IR-079's own commit (`1d1183a9...`), but per GOV-016 Work Order §1's own disclosure, that commit was made **within this same session**, before the Work Order was authored | **Yes — the sole deviation** |

**GOV-016 is independently reconfirmed as the only cycle in this Repository's history where the trigger review's own commit was made within the same session as the citing GOV cycle's authoring, rather than already existing as the prior session's own sealed baseline.** This is the structural fact the future-authorization rule exists to prevent from recurring without explicit, contemporaneous authorization.

## 6. RB-1 Discharge — Ratification Decision

Per Work Order §6's independent re-derivation:

```
GOV-017 RB-1 Decision: Ratified with Qualification — RB-1 Discharged
```

**What RB-1's discharge covers (independently confirmed satisfied):**

| Element | Evidence |
|---|---|
| Genuine OS-process-level launch of the real onedir bundle's `WAR Pro.exe` | `subprocess.Popen`, never an import, never a monkeypatch — ET-063 §7, IR-079 §7, independently re-read |
| GUI-readiness, evidenced by an OS-enumerable top-level window tied to that exact subprocess PID | `_find_window_by_pid`, PID-filtered before title comparison — ET-063, IR-078 §6, IR-079 §9, independently re-read |
| Bundled required config resources present in the frozen bundle | Both structural (composition ordering) and filesystem (direct `_internal/config/*.yaml` inspection) evidence — ET-063 §8, IR-079 §8, independently re-read |
| Clean process exit at code `0` through the application's own unmodified lifecycle, in response to a native `WM_CLOSE` | ET-063 §10, IR-078 §7, IR-079 §10, independently re-read |
| Absence of residual/child process | `tasklist` (ET-063) plus `Win32_Process`/`ParentProcessId` (IR-079 §11, an evidence line ET-063 itself did not produce) — independently re-read |

**What RB-1's discharge does NOT cover (independently confirmed as remaining gaps, tracked elsewhere, not by RB-1):**

| Element | Why it is out of RB-1's scope | Tracked by |
|---|---|---|
| The full Import → Analysis → Committee → Report → Preview → Export workflow, driven inside the frozen binary process itself | Never exercised by ET-063's smoke test (it launches the window and closes it — Work Order §7, independently re-confirmed); this Repository's own IR-061 already distinguishes "frozen binary end-to-end" (process lifecycle) from "complete user workflow" (business logic) as separate concerns | Source-level test suites (ET-059, ET-061, ET-061-R1), run against the interpreter, not the frozen binary — not a Release Blocker item by itself |
| Installer, distribution/zip identity, or release-artifact identity | Never within RB-1's own historical definition (IR-058 §23) | Not separately tracked as a numbered RB; part of the still-undefined Release Gate checklist (RB-9) |
| SHA-256 checksum publication | Not RB-1's subject | RB-4, standing |
| Offline security/dependency review | Not RB-1's subject | RB-6, standing |
| SBOM | Not RB-1's subject | RB-7, standing |
| Unsigned-binary / SmartScreen disclosure | Not RB-1's subject | RB-8, standing |
| Release Gate checklist itself (not yet defined, per ADR-0012 D12) | Not RB-1's subject | RB-9, standing |
| Push / tag / GitHub Release authorization | Not RB-1's subject | RB-11, standing |

**Basis for "Ratified with Qualification" rather than plain "Ratified":** GOV-016's own Catalog/Matrix text records RB-1 as "Discharged" without writing out, in that permanent record, the process-lifecycle-vs-full-workflow distinction that makes the discharge correct. IR-079's K-2 and IR-080's Finding 2 each gesture at adjacent boundaries (no direct `sys.frozen` read; novelty of the discharge) but neither states this specific boundary as plainly as a future reader needs. This cycle's qualification closes that gap in the written record without altering GOV-016's own substantive conclusion, which this cycle independently re-derives as correct.

**Basis for not selecting "Not Ratified":** RB-1's own literal text ("frozen binary end-to-end validation… ") is satisfied by the process-lifecycle evidence produced; this Repository's own prior document (IR-061) already treats "frozen binary end-to-end" as distinct from "complete user workflow," so requiring the latter to discharge RB-1 would be importing a standard this Repository never actually held RB-1 to. Restoring RB-1 to Standing on that basis would be over-correcting a documentation gap into a substantive reversal it does not warrant.

## 7. Effect on RB-2 Through RB-12

Independently reconfirmed unaffected by this cycle — `git diff` of the Catalog and Matrix (§9 below) shows no touch to any RB-2..RB-12 text beyond the single appended qualification clause on RB-1's own status:

| RB | Status after this cycle | Changed by this cycle? |
|---|---|---|
| RB-2 (Desktop Shell/GUI) | Standing (advanced at source level only) | No |
| RB-3 (PyInstaller packaging) | Standing (advanced at source level only) | No |
| RB-4 (SHA-256 checksum) | Standing | No |
| RB-6 (offline security review) | Standing | No |
| RB-7 (SBOM) | Standing | No |
| RB-8 (unsigned-binary/SmartScreen disclosure) | Standing | No |
| RB-9 (Release Gate discharge) | Standing | No |
| RB-10 (REQ-12214..12217 not implemented) | Standing | No |
| RB-11 (push/tag/Release authorization) | Standing | No |
| RB-12 (pre-root fatal-error surface) | Standing (partially advanced only) | No |

**No release-readiness claim is made by this cycle. `v0.3.0` remains explicitly not release-ready.**

## 8. Files Changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — version 1.18.0 → 1.19.0; one clause appended to the REQ-12201..12222 Constraints bullet; one Revision History row appended |
| `spec/governance/traceability-matrix.md` | Modified — one passage appended to the GOV-008 narrative paragraph; the REQ-12201..12222 row's Status cell RB-1 clause edited in place to append the qualification (existing text preserved, not rewritten) |
| `tasks/GOV-017-...-work-order.md` | Created |
| `tasks/GOV-017-...-execution-record.md` | Created (this file) |

`git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports` → empty, independently confirmed after every edit in this cycle. `tasks/ET-063-*.md`, `tasks/IR-078-...md`, `tasks/IR-079-...md`, `tasks/GOV-016-*.md`, `tasks/IR-080-...md`, every ADR, every RCR, and every other pre-existing ET/IR/GOV document remain byte-unmodified (`git status --short` never lists any of them as `M`).

## 9. Validation Commands and Results

```
git status --short
```
`M spec/04-requirements-catalog.md`, `M spec/governance/traceability-matrix.md`, `?? tasks/GOV-017-...-work-order.md`, `?? tasks/GOV-017-...-execution-record.md` (pre-commit), plus pre-existing `?? wheelhouse/`.

```
git diff --check
```
Clean, exit 0.

```
git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports
```
Empty.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
.venv\Scripts\python.exe -m pytest -q
```
**556 passed, 1 failed, 7 skipped, 2 warnings** — identical to IR-080's own baseline (§14 there) and to GOV-016's own baseline. The one failure is the same pre-existing, disclosed, byte-unmodified Catalog-version-guard node (`tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, asserting a stale `"| Version | 1.14.0 |"` literal, now compared against `1.19.0`), unrelated to and not remediated by this cycle, per its own explicit Prohibited Files boundary (test files are forbidden from modification by this Work Order). **0 new failures. This pre-existing failure is recorded, not fixed, per instruction.**

## 10. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate passed | **Met** (§1) |
| 2 | Commit chain independently re-verified against supplied clue | **Met** (§3) |
| 3 | IR-079-commit deviation independently re-derived, not merely accepted from IR-080 | **Met** (§4, Work Order §5) |
| 4 | Ratification bounded exactly per Work Order R-2 (event-specific, non-precedential, no history rewrite, no effect on IR-079/GOV-016/IR-080) | **Met** (§4) |
| 5 | Future authorization rule stated | **Met** (§5) |
| 6 | RB-1 discharge independently re-derived against its own historical definition and intervening cycles | **Met** (§6, Work Order §6) |
| 7 | RB-1 ratification decision is one of the four permitted options, not chosen merely to preserve GOV-016's continuity | **Met** (§6 — "Ratified with Qualification," independently reasoned) |
| 8 | RB-1 discharge-criterion boundary written out (covers / does not cover) | **Met** (§6) |
| 9 | RB-2 through RB-12 independently reconfirmed unaffected | **Met** (§7) |
| 10 | No Requirement ID added/withdrawn/renumbered/reworded; REQ-12213/REQ-12215 states unchanged | **Met** (§8 — only the RB-1 clause and Constraints/Revision-History passages were touched) |
| 11 | Catalog/Matrix edits confined to the minimal appended boundary | **Met** (§8) |
| 12 | Full regression shows no new failure | **Met** (§9) |
| 13 | `pip check` / `git diff --check` clean | **Met** (§9) |
| 14 | No release-readiness claim made; v0.3.0 remains not release-ready | **Met** (§7, Catalog/Matrix text: "Release blocking: Yes" retained) |
| 15 | Commit boundary contains only Governance Documents | To be confirmed at commit time |

## 11. Observations, Limitations, Judgment Calls

1. **This cycle is itself a governance-ratification cycle, not a requirement reconciliation** — its own Definition of Done is correspondingly different in kind from GOV-009 through GOV-016 (no REQ state is advanced; only an RB-1 annotation is qualified).
2. **The "Ratified with Qualification" choice for RB-1** is this cycle's own reasoned judgment, disclosed here and in the Work Order §6, not a mechanical acceptance of IR-080's Observation-level finding. A future organization-independent review of this GOV-017 cycle may weigh this choice, exactly as this Repository's own established practice invites for every cycle's highest-risk item.
3. **No Stop Condition was triggered at any phase of this cycle.** No commit chain mismatch, no missing IR-080 support, no requirement to touch production code or tests, no requirement to modify a sealed ET/IR/GOV document, no Major Nonconformance, and no unattributable tracked modification was found.
4. **This cycle does not claim v0.3.0 is release-ready.** RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11 all remain standing; REQ-12214..12217 remain not implemented; `Release blocking: Yes` is retained verbatim in the Matrix Status cell.
5. **No history rewrite was performed or is recommended.** Commit `1d1183a9293bbb6dca3d20505154c512288f518e` remains exactly as originally created.

## 12. Final status

```
Complete
```

This cycle is a terminal ratification record for the two specific events named in its Objective; it does not itself require, and does not request, a further organization-independent review as a precondition of its own validity, though one remains available to the Repository's own standing two-tier discipline if the user elects to commission it — this cycle does not commission it itself, consistent with the instruction's own explicit "不要啟動背景 agent" / single-session-completion boundary.

## Traceability

GOV-017 (this record); GOV-017 Work Order (Authorized, unedited); trigger: IR-080 (`a1df6f94d30234e98629bed4c7ead560d3373379`) §6 Finding 1, §11 Finding 2, §17 Remediation Recommendations 1–2; IR-079 (`1d1183a9293bbb6dca3d20505154c512288f518e`, unmodified — the commit ratified, not reopened); GOV-016 (`d91d2763907beaf33e54622049155e7a44bd8299`, unmodified — the cycle whose judgment calls are ratified/qualified, not reopened); ET-063 (`9894068d38044ebb1c5b1e10f44880747f64fee9`, Closed, unmodified); IR-078 (unmodified); IR-058 (RB-1's original definition, unmodified); IR-061 (frozen-binary-vs-workflow distinction, unmodified); ADR-0012 (Accepted, unmodified) Phase K item 7, D7, D12; RCR-007 (Approved, unmodified) REQ-12213, REQ-12215; DOC-004 **v1.18.0 → v1.19.0**; `spec/governance/traceability-matrix.md` (GOV-008, RB-1 clause qualified); RB-1 (**Ratified with Qualification** — Discharged, scope bounded per §6); RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12 (**independently reconfirmed unchanged, standing**); Security/SBOM, Release Candidate, checksum publication, code signing, push, tag, GitHub Release (**not started, not authorized, out of scope**); a future organization-independent review of this GOV-017 cycle (**available per this Repository's own standing practice, not commissioned by this cycle itself**).
