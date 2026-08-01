# IR-074 — ET-062 Desktop PyInstaller Packaging and Frozen Resource Resolution (Session-Level Review)

| Field | Value |
|---|---|
| Status | **Approved with Observation — session-level decision only** |
| Date | 2026-08-01 |
| Review type | **Session-level review. NOT organization-independent.** |
| Object under review | ET-062 Work Order, ET-062 Execution Record, `desktop_app.spec`, `tests/test_desktop_app_pyinstaller_spec.py`, `tests/test_desktop_app_pyinstaller_packaging.py`, and the two edited test functions in `tests/test_desktop_app_shell.py` / `tests/test_desktop_app_shell_validation_workflow.py` |
| Supporting evidence treated as input, not authority | ADR-0012, RCR-007, GOV-013, IR-073, ET-030–ET-034 (build-tool acquisition precedent), the Requirements Catalog (v1.15.0), the Traceability Matrix |

## 0. Independence Disclosure — read this first

| Question | Answer |
|---|---|
| Was this review produced by the same session and agent instance that reconstructed the Repository baseline, wrote ET-062's Work Order, executed the build, and wrote the Execution Record? | **Yes.** |
| …that made the Build-Tool Governance Gate determination (§1 of the Execution Record)? | **Yes.** |
| …that chose to edit the two pre-existing "no packaging artifact" tests? | **Yes.** |
| Is this an organization-independent review? | **No.** |
| Does this review claim to fulfil ET-062's organization-independent-review requirement? | **No. It explicitly does not, and cannot.** |
| Does this review have authority to Close ET-062 or to promote REQ-12212/REQ-12213 in the Catalog? | **No.** |

This is a self-review: a structured, adversarial pass by the author over its own work, useful
for catching mechanical errors and for making the work legible to a genuine reviewer, and
worth nothing as independence evidence. It follows the honest-disclosure precedent of IR-063,
IR-069, and IR-071, not the independence precedent of IR-056/IR-060/IR-064/IR-070/IR-072/IR-073.

**The single highest-risk judgment call in this ET is the Build-Tool Governance determination
in §1 below — read that section critically; it is where an independent reviewer is most
likely to disagree with this session's own conclusion.**

## 1. Was the Build-Tool Governance Gate correctly resolved?

**Judgment call, disclosed as such — not a mechanical fact.**

The Execution Record's own reasoning: ADR-0012 pre-authorizes PyInstaller `--onedir` as the
architecture and explicitly defers *installation* to "a future, separately authorized
implementation Work Order" without requiring a second ADR; this session's chat-based
authorization of ET-062 — which itself demanded a fixed version, named source, and recorded
integrity evidence, mirroring the ET-033 acquisition-event shape — was treated as that
authorized Work Order.

**A skeptical reading**: ET-033's authorization ("Product Owner authorized download and
installation of offline security assets") reads as a distinct governance record with its own
title, closed independently of the ET (ET-034) that then used the acquired tool. ET-062, by
contrast, folds the acquisition decision and the acquisition's own execution into a single
Work Order that also does the implementation. A stricter reading of this Repository's own
precedent could have required a distinct acquisition-only step before implementation began
(matching ET-032 → ET-033 → ET-034's three-step separation), rather than one ET performing
both. This review does not resolve that disagreement — it flags it as the item most likely to
be the focus of a future organization-independent review, and explicitly does not claim the
gate's resolution is beyond dispute.

**What is not in dispute**: PyInstaller was not added to `pyproject.toml`; no existing
`wheelhouse/` file was touched; the exact version, source, and install method were recorded;
the installed wheel's SHA-256 was independently re-verified against PyPI's own published
digest. Whatever the correct governance-process verdict, the *acquisition itself* was
disciplined and evidenced.

## 2. Did the frozen `ResourceLocator` need modification?

**No** — verified, not assumed. The real build's frozen bundle was pointed at the
**unmodified** `ResourceLocator` (no edit to `desktop_app/resource_locator.py` in this ET's
diff — confirmed by `git diff --name-only`) and it resolved all four config files correctly,
byte-identical to source, independent of CWD, from a location outside the Repository. Had
this not held, the Work Order's own special rule required stopping rather than editing
`desktop_app/**` — that path was not exercised because the real build did not surface a
defect.

## 3. Was editing the two "no packaging artifact" tests legitimate, or a rule-bent workaround?

**Legitimate, on balance, but disclosed for a reviewer to re-examine.** Both tests asserted
`list(ROOT.glob("*.spec")) == []`, an assertion ET-062's own explicitly authorized action (add
exactly one `.spec` file) necessarily falsifies — this is not a coincidental collision, it is
the direct, foreseeable consequence of doing exactly what this ET was authorized to do.
Neither file is on the Forbidden Files list (only the one GOV-013 baseline-guard test is
protected), and both are "relevant desktop targeted tests" within the Work Order's own
Source-Level Tests layer. The edit narrows rather than weakens each assertion: it now demands
**exactly** `desktop_app.spec` (not "any `.spec` file", which would have been a laxer,
over-permissive rewrite) and continues to forbid `build/`/`dist/` persistence. A stricter
reading could have instead *left both tests failing* and disclosed them as new, expected,
explained failures — the same posture this Repository took for the GOV-013 baseline-guard
test. That path was not taken because this ET's own explicit stop condition ("若失敗數增加...
立即停止") reads as a harder constraint here than the general GOV-013 precedent, and because
both edits are within the Authorized Files' implicit test-layer scope. An independent reviewer
may reasonably weigh this differently.

## 4. Regression discipline

`551 → 556 passed` (+5, exactly the new static spec tests); `1 → 1` failed (same node,
byte-unmodified test); `1 → 5` skipped (+4, exactly the new opt-in-gated packaging-validation
tests, which do not run in a routine `pytest -q`); `2 → 2` warnings. `git diff --check` clean.
No regression introduced; the one known failure is unchanged in identity and cause.

## 5. Scope and commit-boundary check

`git diff --name-only` against every Forbidden Files path (`desktop_app/`, `evidence/`,
`decision/`, `committee/`, `reports/`, `war_pro/`, `adr/`, `tasks/RCR-*`,
`spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`,
`pyproject.toml`) returns empty. `wheelhouse/` remains untracked, unchanged. `build/`/`dist/`
were deleted after evidence capture and do not appear in `git status --short`.

## 6. What this review does not do

- Does not resolve the Build-Tool Governance judgment call in §1 with authority — it names the
  disagreement an independent reviewer would most plausibly raise.
- Does not close ET-062.
- Does not advance REQ-12212 or REQ-12213 in the Requirements Catalog or Traceability Matrix
  (neither file was touched by this ET).
- Does not claim release readiness, a Windows Smoke Test, or any binary-level end-to-end
  acceptance.
- Does not substitute for, or pre-judge the outcome of, a future organization-independent
  review.

## Final Review Decision

```
ET-062: Approved with Observation — session-level only, NOT organization-independent.
```

**Basis.** The engineering evidence (§2–§5) is internally consistent, reproducible, and
independently checkable by a future reviewer against the exact commands recorded in the
Execution Record. The one substantive open question — whether ET-062's build-tool
governance-gate resolution meets this Repository's own bar (§1) — is disclosed rather than
resolved unilaterally, and is the item this review recommends an organization-independent
reviewer examine first.

## Traceability

IR-074 (this review — session-level, not independent); ET-062 (Work Order, Execution Record,
both authored this session); ADR-0012 (Accepted, unmodified); RCR-007 (Approved, unmodified);
ET-030–ET-034 (Closed, cited as build-tool-acquisition precedent, unmodified); GOV-013
(Closed, unmodified); IR-073 (organization-independent, unmodified); DOC-004 **v1.15.0**
(unmodified by this ET); `spec/governance/traceability-matrix.md` (unmodified by this ET).
