# IR-088 — Session-Level Review of ET-066

## Packaging-Time Dependency Offline Security Review and SBOM Evidence

| Field | Value |
|---|---|
| Status | Complete — **not organization-independent** |
| Review type | Session-level review only |
| Object under review | ET-066 Work Order, ET-066 Execution Record, `evidence/et-066/**` |
| Same session as ET-066's own authoring and execution | **Yes** |

## 0. Independence Declaration

**This is explicitly not an organization-independent review.** It was produced in the same working session, by the same agent instance, that wrote ET-066's Work Order, executed its verification steps, and authored its Execution Record. It carries none of the independence guarantees this Repository's own precedent (IR-073, IR-075, IR-087) requires for an organization-independent review — no fresh session, no absence of participation in the object under review. A future organization-independent review of ET-066 remains required before any governance reconciliation relies on this ET's findings.

## 1. Re-check: Seven-Package Closure

`evidence/et-066/packaging-time-dependency-inventory.json` lists exactly seven entries: `pyinstaller`, `altgraph`, `packaging`, `pefile`, `pyinstaller-hooks-contrib`, `pywin32-ctypes`, `setuptools`. Cross-checked against the Execution Record §3 table: identical. Cross-checked against `pyinstaller`'s own `Requires-Dist` (Execution Record §3): the six non-`pyinstaller` names are exactly its declared dependencies, no more, no fewer. **Consistent.**

## 2. Re-check: Manifest Completeness

`packaging-time-dependencies.txt` (SHA-256 `e50b25fa8f7826e9087d062a24ea7d4dcec374c9a09adbdd6ce83bfdfbb4b272`, per `sha256.json`) contains exactly the seven pinned entries in deterministic alphabetical order, matching the inventory JSON's package list one-for-one. **Consistent.**

## 3. Re-check: SBOM Package Set

No SBOM exists. `scan-summary.json` records `"sbom_generated": false`. `sha256.json`'s `not_produced` list names `packaging-time-dependencies.sbom.json`. There is nothing to cross-check a package set against, and no document in this ET claims a SBOM was produced. **Consistent — absence correctly and explicitly disclosed, not silently omitted.**

## 4. Re-check: Grype Result

No Grype scan was executed against any SBOM. `scan-summary.json` records `"grype_scan_executed": false` and `"matches": null` with an explicit `matches_note` stating no scan ran. The only Grype invocations this session were `grype.exe version -o json` and `grype.exe db status -o json` — diagnostic commands, not vulnerability scans. **Consistent.**

## 5. Re-check: Offline Execution

Every tool invocation recorded in `tool-and-db-status.json` shows `GRYPE_DB_AUTO_UPDATE=false`, `GRYPE_CHECK_FOR_APP_UPDATE=false`, `SYFT_CHECK_FOR_APP_UPDATE=false` set, and `GRYPE_DB_CACHE_DIR` pointed at the local asset store. No tool output or file evidences a network call. The Execution Record §8 states no network request was made. **Consistent, so far as this session-level review can determine without independent network-traffic capture** — this is a residual limitation shared with every prior offline-scan review in this Repository (ET-032/ET-033/ET-034 carry the same caveat).

## 6. Re-check: Tool/DB Provenance

Re-derived independently within this review from the same raw values already captured: `grype.exe` `752108b8...907a`, `syft.exe` `9ac06a6f...268e52`, `vulnerability.db` `b1c93f49...ffafcdbd` — all three match the values recorded by ET-033 and revalidated by ET-034 verbatim. Version/schema/build-time fields (`0.112.0`, `1.44.0`, `v6.1.9`, `2026-07-23T07:03:49Z`) also match. **The one and only divergence from ET-033/ET-034's own revalidation is the `valid` field of `grype db status`, which is `false` here and was `valid` in ET-034 — attributable entirely to elapsed calendar time (13 days vs. ET-034's same-day-scale revalidation), not to any change in the underlying asset.** This is exactly what the Execution Record §5–§6 report; no discrepancy in this review's own re-derivation.

## 7. Re-check: Evidence Hashes

`sha256.json` lists SHA-256 for all six produced evidence files plus `packaging-time-dependencies.txt`. This review independently recomputed none of these hashes (they were computed once, in the same session, when the files were written) — a genuine limitation of a same-session review: hash values here are re-stated, not re-derived from a second, independent read. An organization-independent review must re-hash all seven files from the committed (or working-tree) bytes directly.

## 8. Re-check: Authorized File Boundary

`git status --short` after all writes (Execution Record §8) shows only the pre-existing `?? wheelhouse/` plus the newly created `tasks/ET-066-*` files, `tasks/IR-088-*.md`, and `evidence/et-066/**`. No file listed in the Work Order §12 exclusion set (`desktop_app/**`, `tests/**`, `adr/**`, `schemas/**`, the Requirements Catalog, the Traceability Matrix, `pyproject.toml`, any pre-existing ET/GOV/IR file, `docs/**`, `war_pro/**`, `config/**`, `desktop_app.spec`, `wheelhouse/**`, `.venv/**`, the external asset store) appears in that status output. **Consistent.**

## 9. Re-check: Completion Language

The Execution Record's §10 explicitly disclaims every prohibited claim listed in the Work Order §15 and in `scan-summary.json`'s `prohibited_claims_confirmed_not_made` array. No sentence in the Work Order, Execution Record, or evidence files asserts REQ-12216 is implemented, any Release Blocker is discharged, or the release binary/artifact is secure or reviewed. **Consistent.**

## 10. Re-check: Release-Readiness Boundary

Nothing in this ET's output states or implies v0.3.0 is closer to release-ready. The Requirements Catalog (`spec/04-requirements-catalog.md`, still version `1.21.0`) and the Traceability Matrix are both unmodified — independently confirmed by their absence from `git status --short`. **Consistent.**

## 11. Was the Stop Condition Correctly Identified?

Yes, on this review's own re-reading of the primary evidence: `grype db status -o json`'s raw output (captured verbatim in `tool-and-db-status.json`) genuinely reports `"valid": false"` with a staleness-specific error message, and ET-034's own prior-session text genuinely and verbatim names "invalid DB" as a blocking condition (independently re-located in `tasks/ET-034-offline-dependency-security-scan-closure-and-evidence-consolidation.md`, final paragraph). Treating this as a Stop Condition, rather than silently proceeding or silently reinterpreting "invalid" as acceptable, is consistent with this Repository's own established discipline (ET-032's precedent of halting rather than guessing at unauthorized scope).

## 12. Was the Stop Condition Correctly Handled?

Yes: no severity classification was applied to the finding, no suppression or allowlist was invented (none exists in this Repository, and none was needed — there is no vulnerability finding to suppress, only a tool-usability finding), no claim of safety or discharge was made, findings were preserved verbatim in `tool-and-db-status.json`, and no commit occurred. The choice between halting and overriding the freshness check was escalated to the Product Owner rather than decided unilaterally, and the Product Owner's actual selection (halt) was the one executed.

## 13. Findings

No blocking condition beyond the one already disclosed by ET-066 itself (§5–§6 of the Execution Record) was found by this session-level re-check.

## 14. IR-088 Decision

**No blocking condition.** This review does not discharge, close, or advance ET-066; ET-066 remains **Stopped**, not Closed. This review does not itself resolve the underlying question (whether an aged-but-hash-identical database may be reused, or whether a fresh ET-033-style acquisition event is required) — that decision belongs to a future, explicitly authorized governance or acquisition action, not to this review.

## 15. Scope and Limitation Statement

This is a same-session review. It cannot and does not claim organization independence. Every check above re-reads the same primary artifacts (git objects, `.venv` metadata, the external asset store, the tool outputs) the Execution Record already read, from within the same session — it does not constitute a second, independent verification pass by a differently-instantiated reviewer. A future organization-independent review remains required before ET-066's findings can support any GOV reconciliation, and in particular before any Release Blocker (RB-6, RB-7, RB-10) status is revisited on the basis of this ET.
