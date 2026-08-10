# GOV-025 - RB-3 (PyInstaller Packaging) Reconciliation Disposition (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own detailed governing instruction (naming the exact reconstruction gates, the disposition question, the qualification boundary, the Catalog/Matrix append-only rule, the no-other-RB rule, the no-rebuild rule, and the Acceptance Criteria) is the authorization source, not a Repository-resident artifact — the same structural disclosure IR-058/GOV-014/GOV-016/GOV-019/GOV-020/GOV-024 all recorded for their own authorizing instructions. |
| Date | 2026-08-10 |
| Identifier | **GOV-025** — `git ls-files "tasks/GOV-025*"` and `git ls-files "tasks/IR-112*"` both returned no hit before this file was created; both independently confirmed unclaimed. Highest prior GOV is GOV-024; highest prior IR is IR-111. |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | **GOV-016 Work Order §5**'s own disclosed boundary: "Why RB-2/RB-3 are deliberately left untouched by this cycle, despite arguably being satisfiable by the same reasoning... a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so." This cycle is that future GOV cycle, re-scoped to RB-3 only (not RB-2). |
| Precedent | GOV-016 (RB-1/RB-5 individual discharge), GOV-019 (RB-8), GOV-020 (RB-6), GOV-024 (RB-7) — each a single-Release-Blocker reconciliation disposition citing already-committed, already-independently-reviewed ET evidence, performing no new engineering work. This is the fifth repetition of that structural pattern and the first to revisit a blocker an earlier cycle explicitly declined to touch as out-of-scope. |
| Type | **Governance Reconciliation / Release Blocker Disposition, not Runtime Development.** No new capability, no new ET, no product-code or test change, no rebuild. |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `4ba01f9886b21b1bd6ebf82a9c39acdb8f2b8409` (IR-111); parent `8d905f61ee20fc11fdd5d0e30473eace301c01f3` (GOV-024); ahead 69 / behind 0 vs `origin/main`; tags `v0.1.0`, `v0.2.0` only, none at HEAD; `git status --short` exactly `?? wheelhouse/`; `git diff --check` clean, exit 0; no staged files; no git operation in progress — independently re-verified this session, not accepted from any provided clue. |

## 2. Objective

Reconstruct RB-3's exact original criterion (IR-058 §23), reconstruct the full ET-062 → IR-074 → IR-075 and ET-063 → IR-078 → IR-079 evidence chains from primary sources, determine on the merits — not by mechanically quoting GOV-016's "arguably satisfiable" aside — whether that independently-reviewed evidence now satisfies RB-3's governing criterion sufficiently for discharge, and if so, register **RB-3 Discharged** in the Requirements Catalog and Traceability Matrix, qualified precisely, with no other Requirement or Release Blocker touched and no release-readiness claim made. **Nothing else.**

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record, `tasks/IR-112-...md` (session-level review, if the disposition is not Stopped). **Forbidden**: `desktop_app/**`, `tests/**`, `desktop_app.spec`, `evidence/**`, `decision/**`, `committee/**`, `reports/**`, `war_pro/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, `tasks/RR-002-*` (sealed historical snapshot), every pre-existing committed ET/IR/GOV document (ET-062, ET-063, IR-074, IR-075, IR-078, IR-079, GOV-014, GOV-015, GOV-016, IR-080, GOV-017, IR-081, GOV-018 through GOV-024, IR-107, IR-109, IR-111 — all sealed, must not be edited), any PyInstaller build, any `.spec` modification, any binary artifact, any Security/SBOM/Release Candidate/checksum/signing/version-bump/push/tag/GitHub Release action.

## 4. Repository Reconstruction Gate — performed before any write

See §1's baseline table. Additionally scanned: highest GOV ID (`GOV-024`), highest IR ID (`IR-111`), highest ET ID (`ET-071`); no `GOV-025`/`IR-112` collision; no unexplained tracked drift; no staged content; no unexpected `v0.3.0` tag or Release; `git tag --points-at HEAD` empty. **No Stop Condition triggered.**

## 5. RB-3 Criterion Reconstruction

Fresh-read `tasks/IR-058-gov-010-independent-governance-closure-review.md` §23 in full (the original definition) and every subsequent authoritative mention (`git grep -n "RB-3" -- tasks/ spec/`, ~30 hits, all independently re-read in context, not sampled).

| Finding | Value |
|---|---|
| Original wording (IR-058 §23) | **RB-3 — "PyInstaller packaging" — Standing — "no packaging tool installed, no `[build-system]` in `pyproject.toml`"** |
| Why Standing at origin (2026-07-29) | At GOV-010's baseline, no `.spec` file, no build, no `dist/`, no binary, and no packaging tool of any kind existed anywhere in the Repository or its `.venv`. |
| Does the criterion cover PyInstaller/toolchain availability? | **Yes** — it is the literal subject of the original wording. |
| Does the criterion cover packaging configuration / `.spec`? | **Yes**, by necessary implication — "PyInstaller packaging" cannot be satisfied by tool installation alone without a working `.spec` that actually builds. |
| Does the criterion cover onedir build success? | **Yes**, by the same necessary implication — an uninvocable or failing `.spec` would not constitute "packaging." |
| Does the criterion cover frozen artifact existence? | **Yes** — a build that produces no artifact is not a completed packaging act. |
| Does the criterion cover frozen resource resolution? | **No, not by RB-3's own original wording.** RB-3's text names only the packaging mechanism ("no packaging tool installed, no `[build-system]`"), not resource-resolution correctness — that concern is REQ-12213's own, tracked separately and historically folded into RB-1 ("frozen binary end-to-end validation"), not RB-3. This is confirmed by IR-058 §23 itself listing RB-1 and RB-3 as two textually distinct blockers, and by GOV-016 Work Order §5 treating RB-1 (end-to-end/subprocess evidence) and RB-3 (the packaging mechanism ET-062 itself produced) as separate, individually named blockers with separate evidence. |
| Does the criterion cover real-process launch / clean exit? | **No, not by RB-3's own original wording** — that is RB-1's and RB-5's own named territory ("frozen binary end-to-end validation," "Windows 11 smoke test"), independently discharged already by GOV-016/GOV-017. Including it in RB-3's own criterion would duplicate RB-1/RB-5, which this Repository's own practice (GOV-016 Work Order §5, IR-080 §12) treats as a distinct blocker specifically because RB-1/RB-3 were "named for" different ETs (RB-1/RB-5 for ET-063, RB-3 for ET-062). |
| Any newer governance expansion or narrowing of RB-3's own text? | **None found.** `git grep -n "RB-3"` across every GOV/ET/IR document from GOV-010 forward shows RB-3 quoted or referenced with the single, unchanging parenthetical "(PyInstaller packaging)" and the unchanging status word "Standing" in every cycle through GOV-024/IR-111 — no cycle before this one ever amended RB-3's own criterion text, only its status. |
| Installer / signing / checksum / SBOM / auto-update / reproducible build | **Not part of RB-3.** Independently confirmed absent from every occurrence of RB-3's own text; those concerns are RB-4 (checksum), RB-6 (security review), RB-7 (SBOM, Discharged by GOV-024), RB-8 (SmartScreen disclosure, Discharged by GOV-019), and RB-9 (Release Gate) — each separately named and separately tracked, none of which this cycle touches. |

**Reconstructed RB-3 criterion, precisely bounded:** *a PyInstaller packaging tool is installed and used to produce a real, working `--onedir` build of the Desktop MVP entry point, from a `.spec` file, resulting in a real frozen artifact.* Resource-resolution correctness and real-process launch/exit are not part of RB-3's own original text but are included below in the Criterion-to-Evidence Matrix for completeness, per this cycle's own governing instruction, without importing them into RB-3's operative definition.

## 6. ET-062 Evidence (fresh re-read, not accepted from any summary)

`tasks/ET-062-*-work-order.md` (141 lines) and `tasks/ET-062-*-execution-record.md` (193 lines) re-read in full.

| Item | Finding |
|---|---|
| PyInstaller version/source | `6.21.0`, PyPI `https://pypi.org/simple`, SHA-256 `7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7` — installed into the untracked `.venv` only, never added to `pyproject.toml` |
| `.spec` existence | `desktop_app.spec`, Repository root, onedir semantics only (`EXE(..., exclude_binaries=True)` + `COLLECT(...)`, no onefile form anywhere) |
| Build success | `.venv\Scripts\pyinstaller.exe desktop_app.spec --noconfirm --clean` — exit success; a second, independent build inside `tmp_path_factory` by the opt-in test suite — both produced a real `dist/WAR Pro/WAR Pro.exe` + `_internal/` bundle |
| Resource resolution (ET-062's own tier) | The real, unmodified `ResourceLocator`, pointed at the real bundle with `sys.frozen`/`sys.executable` monkeypatched onto the **test's own hosting interpreter** (not a synthetic fixture — a real, on-disk PyInstaller output), resolved all four `config/*.yaml` files, byte-identical to source, CWD- and source-tree-independent |
| Prohibited resources | Bundle walked (`rglob("*")`) against `{war_pro, schemas, docs, references, spec, adr, tasks, examples, templates, wheelhouse, tests, .git}` — zero matches |
| Regression | 551→556 passed (+5 static spec tests), 1 pre-existing unrelated failure unchanged, +4 opt-in-skipped, 0 warnings change |
| Claim boundary (ET-062's own) | REQ-12212: "engineering implementation completed... not claimed implemented/satisfied/closed." REQ-12213: "frozen packaging verification completed... binary-level end-to-end UI acceptance remains pending." |

## 7. IR-074 / IR-075 Authority (fresh re-read)

| Document | Independence | Decision | Defect / Condition |
|---|---|---|---|
| IR-074 | **Session-level, explicitly not organization-independent** (same session/agent as ET-062's authoring/execution) — self-disclosed at §0 | Approved with Observation — session-level only | None found; not authoritative for closure by its own disclosure |
| IR-075 | **Organization-independent** — fresh session, no transcript continuity, independently re-derived every finding from git objects, source diffs, re-executed tests, and one externally-verified PyPI SHA-256 re-fetch (§Phase 0, independently re-checked here: all eight self-check questions answered "No"/"Yes" correctly, matching this Repository's own established organization-independent pattern) | **Approved with Observation** | **No Defect. No blocking Condition.** Three low/informational findings (F-1, F-2, F-3), none blocking |

IR-075's own closure-eligibility table (§10, re-read verbatim) states: *"Is ET-062 Eligible for Closure? Yes. This organization-independent review found no Defect and no blocking Condition."* This review's authority is independently re-confirmed sound: its Phase 0 independence disclosure is complete, its own re-derivations (PyPI provenance, source-level re-reading of `desktop_app.spec` and `resource_locator.py`, re-executed regression) are genuine primary-source checks, not citations of ET-062's own prose.

## 8. IR-075 Finding F-2 Reconstruction (exact wording, fresh re-read)

> "No test in this Repository, before or after ET-062, has executed the frozen `WAR Pro.exe` as an actual OS subprocess and observed its own, self-set `sys.frozen`/`sys._MEIPASS` values; the new packaging-validation test instead monkeypatches those attributes on the pytest-hosting interpreter while pointing at a real, on-disk PyInstaller-built bundle... the residual gap is explicitly assigned to the future Windows 11 Smoke Test (ADR-0012 D12/REQ-12215) — not overclaimed as already closed."

F-2 is a **REQ-12213 residual** (frozen-binary end-to-end / real-subprocess evidence), not a packaging-mechanism gap — IR-075 §3 already found the `.spec`/onedir/build/artifact/prohibited-resource dimensions of ET-062's own packaging work fully sound with "no defect found," independent of F-2. F-2 concerns what RB-1/RB-5 (not RB-3) track.

## 9. ET-063 Evidence (fresh re-read)

`tasks/ET-063-*-work-order.md` (154 lines) and `tasks/ET-063-*-execution-record.md` (192 lines) re-read in full. Real onedir build inside `tmp_path_factory` (outside Repository); real `subprocess.Popen` launch of `WAR Pro.exe` (never an import); real OS-level window titled `"WAR Pro"` located by exact-PID match (`EnumWindows`/`GetWindowThreadProcessId`/`GetWindowTextW`); native `WM_CLOSE` sent to that handle; process exited on its own at code `0`, twice, with no lingering process (`tasklist` confirmed); `_internal/config/*.yaml` presence independently confirmed by direct filesystem inspection. This reuses ET-062's own `.spec` and packaging precedent without re-deriving it — the same bundle-build mechanism RB-3 concerns is exercised again here as the vehicle for a genuine OS-process launch.

## 10. IR-078 / IR-079 Authority (fresh re-read)

| Document | Independence | Decision |
|---|---|---|
| IR-078 | **Session-level, explicitly not organization-independent** (self-disclosed §0) | Approved with Observation — session-level only |
| IR-079 | **Organization-independent** — fresh session, all six independence self-check questions answered "No"/correctly at §0, re-executed the opt-in smoke test twice more with fresh PIDs/hwnds/builds, independently re-verified Windows 11 environment via `Get-CimInstance`, independently supplemented a child-process check (`Win32_Process`/`ParentProcessId`) beyond what ET-063 itself performed | **Approved with Observation.** **No Defect. No blocking Condition.** Two low/informational carried-forward findings (K-1, K-2) plus one new strengthening finding (I-1) |

IR-079 §17 states plainly: *"ET-063 is not treated as Approved merely because its own Execution Record marks it 'Complete.'... No overclaim, no underclaim, no architecture drift... and no Prohibited File touched."*

## 11. F-2 Closure Assessment

**Evidence chain: IR-075 F-2 → ET-063 execution → independent review authority.**

IR-079 §14 states directly: *"The specific gap IR-075 Finding F-2 named... is now discharged by real, reproduced evidence."* This is not merely a "similar but different" gap — ET-063's own trigger (Work Order §1 Trigger field) names IR-075 Finding F-2 verbatim as its reason for existing, and its Objective (§5) is worded to close exactly that gap ("gather external, non-invasive evidence that... the process reaches a working GUI state... and exits cleanly"). **F-2 is directly closed by ET-063, independently confirmed by IR-079.** This closure is relevant to RB-1/RB-5 (already discharged, GOV-016/GOV-017) and to REQ-12213 (already advanced, GOV-016) — it is cited here only as corroborating strength for RB-3's own, narrower packaging-mechanism criterion (§5 above), not as RB-3's own primary evidence, which is ET-062/IR-075 directly.

## 12. ET-069 Supplementary Evidence (fresh re-read, supplementary only)

`tasks/ET-069-release-candidate-artifact-build-work-order.md` and its Execution Record re-read. ET-069 reuses the identical, unmodified `desktop_app.spec` ET-062 produced (`git diff --name-only` confirms `desktop_app.spec` untouched by ET-069) to build a Release Candidate artifact (ZIP + EXE), independently reinforcing that the same onedir packaging architecture remains stable and reproducible across a later session. **ET-069 does not replace or substitute for ET-062/IR-075's own authority** — it is treated here strictly as supplementary corroboration that the packaging mechanism RB-3 concerns continues to work, not as this cycle's primary evidence, and it does not by itself discharge anything.

## 13. Criterion-to-Evidence Matrix

| RB-3 Criterion | Primary Evidence | Review Authority | Status |
|---|---|---|---|
| Packaging tool installed and provenance-verified | ET-062 §2 (PyInstaller 6.21.0, PyPI, SHA-256) | IR-075 §2 (independent PyPI re-fetch, byte-identical) | **Met** |
| `.spec` configuration (onedir only) | ET-062 §5, `desktop_app.spec` | IR-075 §3 ("no defect found") | **Met** |
| Onedir build succeeds | ET-062 §6 | IR-075 §3; independently re-run twice more by ET-063/IR-079 (4 fresh builds total) | **Met** |
| Frozen artifact existence | ET-062 §7 (`dist/WAR Pro/WAR Pro.exe` + `_internal/`) | IR-075 §3; re-confirmed by ET-063/IR-079 fixtures | **Met** |
| Frozen resource resolution | ET-062 §8 (real bundle, monkeypatched interpreter) + ET-063 §7 (real subprocess, no monkeypatch, GUI-readiness + filesystem check) | IR-075 §4 ("real-bundle-driven"); IR-079 §8 | **Met** (exceeds RB-3's own literal requirement, which does not itself demand this) |
| Real-process launch / clean exit | ET-063 §5–§6 (real `subprocess.Popen`, native `WM_CLOSE`, exit code `0`, ×4 reproductions) | IR-079 §9–§10 | **Met** (not part of RB-3's own original wording — see §5 above; included here per this cycle's own governing instruction) |

**No criterion is Unmet or Partially Met.**

## 14. Core Governance Question

*Do the independently reviewed ET-062 + ET-063 evidence chains satisfy RB-3's governing criterion sufficiently for discharge?*

```
Yes — Discharge.
```

**Basis, not derived from GOV-016's "arguably satisfiable" aside alone:** RB-3's own reconstructed criterion (§5) — a packaging tool installed, a working onedir `.spec`, a successful build, and a real frozen artifact — is met entirely and specifically by ET-062's own evidence, independently reviewed by IR-075 with no Defect and no blocking Condition (§7, §13). This is the same literal-satisfaction reasoning this Repository has now applied five times (GOV-016 for RB-1/RB-5, GOV-019 for RB-8, GOV-020 for RB-6, GOV-024 for RB-7): when a Release Blocker's own original text is read literally against real, independently-reviewed, reproduced evidence — not against a broader release-readiness bar the blocker's own text never stated — and that literal text is satisfied, this Repository's own established practice discharges that specific blocker while leaving every other blocker exactly as recorded. RB-3's case is, if anything, more direct than RB-1's was: RB-3 is named for ET-062 specifically, and ET-062 is precisely the "PyInstaller packaging" work RB-3's own text names, without requiring the additional, harder question RB-1 required (whether a monkeypatched-interpreter verification counts as "end-to-end"). ET-063's real-subprocess evidence (§9, §13) additionally, independently reinforces every dimension of this determination beyond what RB-3's own text strictly demands.

## 15. Qualification Boundary

If discharged, RB-3's discharge covers **only**:
- PyInstaller onedir packaging tool acquisition, with provenance verified;
- a working `.spec` producing a real onedir build;
- a real frozen artifact (`WAR Pro.exe` + `_internal/`) existing and structurally sound (no prohibited Repository resource bundled);
- frozen resource resolution validated, both via a real-bundle/monkeypatched-interpreter test (ET-062) and via a genuine OS-subprocess launch with GUI-readiness and filesystem confirmation (ET-063).

RB-3's discharge does **not** imply and must not be read to imply: an installer exists; the binary is signed; a checksum has been published (RB-4, Standing); an SBOM is complete (RB-7 — separately Discharged by GOV-024, not by this cycle); auto-update exists; any push/tag/GitHub Release/publication authorization exists (RB-11, Standing); a Release Gate has been discharged (RB-9, Standing); or that v0.3.0 is release-ready in any respect.

This cycle discharges **RB-3 only**. It does **not** discharge, narrow, waive, reinterpret, or otherwise touch RB-1, RB-2, RB-4, RB-5, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, or RB-12 — each is independently re-confirmed at its last-recorded state (RB-1/RB-5 Discharged, GOV-016/GOV-017; RB-6 Discharged, GOV-020; RB-7 Discharged, GOV-024; RB-8 Discharged, GOV-019; RB-2/RB-4/RB-9/RB-10/RB-11/RB-12 Standing/partially advanced) and must not be re-litigated by this cycle under any outcome.

## 16. REQ Relationship

REQ-12212 (packaging, ADR-0012 D4/D12) is already, since GOV-014, recorded **"implemented at source level (engineering-complete), release-unverified"** — the ceiling GOV-014 explicitly determined IR-075's evidence supported. REQ-12213 is already, since GOV-016, recorded **"implemented (engineering-complete), release-unverified."** Neither requires any further advancement by this cycle: RB-3's own discharge is a Release-Blocker-tier act, distinct from and downstream of the Requirement-tier advancement GOV-014/GOV-016 already performed. **This cycle makes no Requirement status change of any kind.**

## 17. Catalog / Matrix Change Rule

Append-only, following this Repository's own established precedent (GOV-016/019/020/024): one new Catalog Revision History row; one appended sentence to the Matrix's GOV-008 narrative paragraph; a surgical, in-place edit moving RB-3 out of each trailing "remains exactly as previously recorded" enumeration and into a "Discharged by GOV-025" clause, mirroring exactly how GOV-016/019/020/024 each recorded their own single-RB discharge. No sealed prose is rewritten; no other Requirement or RB item's text is touched.

## 18. No-Other-RB / No-Rebuild / Release-Readiness Rules

No RB other than RB-3 is touched (§15). No PyInstaller build, `.spec` edit, or binary mutation is performed by this cycle — every claim above is evidenced entirely from already-committed, already-independently-reviewed documents and already-executed commands cited by them, re-verified in this session only via `git`/`pytest`/`pip check`, never via a new build. `v0.3.0` remains explicitly **Not Ready**; Release blocking remains **Yes**; RB-4, RB-9, RB-10, RB-11, RB-12 each remain independently sufficient standing blockers regardless of this cycle's own outcome.

## 19. Acceptance Criteria

1. RB-3 criterion reconstructed unambiguously (§5). 2. ET-062 packaging build evidence verified (§6). 3. IR-075 organization-independent authority valid (§7). 4. IR-075 F-2 exact residual gap identified (§8). 5. ET-063 directly fills that residual gap (§11). 6. ET-063 organization-independent review authority valid (§10). 7. No unresolved Defect/blocking Finding remains (§7, §10). 8. No rebuild required (§18). 9. Qualification accurate (§15). 10. Catalog/Matrix append-only (§17). 11. No other RB/Requirement change (§15, §16). 12. Release readiness remains Not Ready (§18).

## 20. Stop Conditions

Would trigger on: IR-075 F-2 not actually filled by ET-063; IR-078/IR-079 authority defective; ET-063 artifact identity unbound from ET-062; RB-3 criterion requiring new engineering evidence; discharge requiring a rebuild; a material Catalog/Matrix contradiction; unexpected drift or publication-state change; an ID collision. **None triggered** — see §4–§13.

## 21. Review requirements

A session-level IR (`tasks/IR-112-...md`) must be authored in the same session, explicitly disclosing same-session/non-independent status, before any commit. This cycle does **not** create, and must not be read as creating, an organization-independent review.

## 22. Commit rule

Exactly one local commit, containing only this Work Order, its Execution Record, the Catalog edit, and the Matrix edit (IR-112 is authored and committed separately if the Repository's own established two-file-commit precedent for GOV+IR pairs applies — see Execution Record for the final commit-boundary decision). No push, no tag, no amend, no squash, no history rewrite.

## Traceability

GOV-025 (this Work Order); trigger: GOV-016 Work Order §5 ("a future GOV cycle may revisit RB-2/RB-3... if ever re-scoped to do so"); IR-058 §23 (RB-3's original definition, unmodified); ET-062 (Closed, `fc8c47a4`, unmodified) — RB-3's own primary evidence; IR-074 (session-level, unmodified), IR-075 (organization-independent, `8231ee79`, unmodified) — the review this cycle's disposition rests on; ET-063 (Closed, `9894068d`, unmodified) — corroborating evidence; IR-078 (session-level, unmodified), IR-079 (organization-independent, `1d1183a9`, unmodified); GOV-014 (Closed, unmodified) — REQ-12212's ceiling; GOV-016 (unmodified) — RB-1/RB-5 discharge precedent and this cycle's own trigger; IR-080 (unmodified) — confirmed no contradiction in leaving RB-3 untouched by GOV-016; GOV-017 (unmodified); GOV-018 through GOV-024 (unmodified) — RB-4/RB-6/RB-7/RB-8/RB-9/RB-10/RB-11/RB-12 precedent chain; ADR-0012 (Accepted, unmodified) D4/D7/D12; RCR-007 (Approved, unmodified) REQ-12212/REQ-12213; DOC-004 (**to be appended, not rewritten**); `spec/governance/traceability-matrix.md` (GOV-008, **to be appended, not rewritten**); RR-002 (sealed historical snapshot, **not touched**); RB-1, RB-2, RB-4, RB-5, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12 (**unaffected by this cycle, each independently reconfirmed at its own last-recorded state**).
