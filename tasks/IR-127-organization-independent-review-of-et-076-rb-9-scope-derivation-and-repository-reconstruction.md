# IR-127 — Organization-Independent Review of ET-076 (RB-9 Scope Derivation and Repository Reconstruction)

| Field | Value |
|---|---|
| Document ID | IR-127 |
| Reviews | ET-076 Work Order and Execution Record; IR-126 is reviewed only for its stated session-level boundary |
| Review type | **Organization-independent review** |
| Date | 2026-08-11 |
| Status | **Approved with Observation** |

## 0. Organization-Independence Gate

| Question | Answer |
|---|---|
| Did this reviewer author or participate in the ET-076 Work Order? | No. |
| Did this reviewer author or participate in the ET-076 Execution Record? | No. |
| Did this reviewer author or participate in IR-126? | No. |
| Did this reviewer perform ET-076's RB-9 scope derivation? | No. |
| Does this reviewer have continuity with an earlier ET-076 session transcript? | No. |
| Did this reviewer form a substantive judgment from a prior session memory? | No. |
| Did this reviewer edit an ET-076-reviewed document in this session before this review? | No. |
| Is any other authorship, execution, or continuity conflict known? | No. |

**Gate result: Passed.** This review was reconstructed from the committed repository, Git objects, and fresh command output. IR-126 truthfully identifies itself as same-session and non-independent; it neither supplies nor substitutes for this review.

## 1. Fresh Repository and Git Baseline

| Check | Observed value |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `7a0572fdc9e2ee667b64d6e5297e8ba701f43dc2` |
| HEAD subject | `docs(et-076): rb-9 scope derivation and repository reconstruction` |
| HEAD parent | `8ce94e8fdae88440531eba6f01876de7ae5145c1` (`docs(ir-125): organization-independently review gov-027 rb-12 pre-root fatal error surface governance disposition`) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 84 ahead / 0 behind (`origin/main...HEAD`) |
| Worktrees | One: this repository on `main` |
| Local tags | `v0.1.0`, `v0.2.0` only |
| Remote tags | `v0.1.0`, `v0.2.0` only (`git ls-remote --tags origin`) |
| `v0.3.0` tag | Absent locally and remotely |
| Tracked working-tree changes / staged changes | None |
| Untracked content | `wheelhouse/` only; pre-existing and excluded from this review and commit |
| `git diff --check` / cached check | Clean |

The local governance lineage is ahead of the remote, not divergent from it: `origin/main` is an ancestor of the current `main`. No post-ET-076 commit exists at this baseline. ET-076 and IR-126 both exist in commit `7a0572f`, whose parent is `8ce94e8f`; they are therefore on current `main` ancestry. The next unclaimed IR identifier is **IR-127**; no ID collision was found.

## 2. Governing Authority and RB-9 Provenance

1. **Origin.** `IR-058` §23 is the first committed definition of RB-9: “Release gate discharge (the ADR-0012 binary-asset Release Gate)” with state Standing. Its commit is `756b6d1`.
2. **Architecture and requirements authority.** ADR-0012 D12 requires a new binary-asset Release Gate before a v0.3.0 tag or Release. RCR-007 provides REQ-12214: the release binary/zip must be accompanied by a **published** SHA-256 checksum.
3. **Reusable gate authority.** `spec/governance/release-readiness-checklist.md` is the reusable formal Release Gate. It defines Sections A–H and its Gate Decision rule: any incomplete, unsupported, inconsistent, or blocked applicable item requires **Not Ready**.
4. **Version-specific instantiation and snapshot.** RR-002 is the v0.3.0 checklist instantiation, adds the D12 section, and records **Not Ready**. Its sole file-history commit is `2f118f5`; no later commit modifies it. It is thus a sealed historical snapshot, not a mutable current decision record.
5. **Current blocker disposition.** GOV-021 is the latest document that supplies operative RB-9 reasoning: checksum engineering evidence did not satisfy the complete Release Gate, so RB-9 remains Standing. Later GOV-022 through GOV-027 do not supersede that disposition; IR-125 reconfirms it.

No precedence conflict was found. ADR-0012/RCR-007 define the release obligations; the reusable checklist defines the gate mechanics; RR-002 is a version-specific evidence snapshot; GOV-021 and subsequent independently reviewed governance records carry current blocker disposition. ET-076 and IR-126 are evidence/reconstruction work products, not disposition authority.

## 3. RB-9 Scope Determination

**Decision: Confirmed with Qualification.**

ET-076 correctly rejects a Section-H-only reading. RR-002 §5 maps RB-9 directly to “the overall D12 section and the overall Gate Decision”; the Gate Decision in turn applies every applicable item in the reusable checklist's Sections A–H. Accordingly, Sections A–H, D12, and the Gate Decision must be evaluated to determine whether the binary-asset Release Gate can be discharged.

The qualification is material but non-blocking: D12 is the direct ADR-0012-specific RB-9 mapping, while A–H enter RB-9 through the checklist's aggregate Gate Decision. ET-076's shorthand “Sections A–H + D12 + overall Gate Decision” is sound as an evaluation scope, but must not be read as saying every A–H item is itself a literal D12 sub-item. No omitted controlling item or contrary later authority was found.

## 4. Evaluation versus Discharge

- **Evaluation before publication: permitted.** RR-002 demonstrates an evaluation-only, pre-publication readiness review that reached Not Ready without authorizing any remote action. A future fresh RR may repeat that assessment against a new baseline.
- **Discharge before publication: not supported.** Section H requires an `Approved for Release` record, release-commit identification, matching version tag, explicit push/publication authority, and post-publication verification where in scope. RR-002 D12 Items 1, 3, and 4 are also publication-dependent. The Gate Decision cannot be Approved while those applicable items remain incomplete.

ET-076's distinction is therefore confirmed. Evaluation is not publication authorization; publication authorization is also not evidence that publication has occurred.

## 5. Dependency Verification

| Item | Current formal state | Relationship to RB-9 |
|---|---|---|
| RB-4 | Standing; checksum engineering evidence exists, but REQ-12214 publication remains unmet (GOV-021) | D12 Item 1 input; prerequisite to a positive RB-9 Gate Decision |
| RB-10 | Standing; its sole constituent is REQ-12214 (GOV-020/GOV-022/GOV-023) | Section A and D12 Item 1 input; prerequisite to a positive Gate Decision |
| RB-11 | Standing; no push/tag/GitHub Release authority exists | Section H input; prerequisite to a positive Gate Decision |
| REQ-12214 | `implemented (engineering-complete), release-unverified` | Evidence and status input to RB-4/RB-10 and D12 Item 1 |

The direction **RB-4 / RB-10 / RB-11 → RB-9** is confirmed as a discharge dependency. It does not reverse their own independent criteria, and no circular dependency was found. Evidence may be shared (notably ET-073/ET-074 checksum evidence), but a shared evidence source does not itself discharge any blocker.

## 6. RB-4, RB-10, RB-11, and REQ-12214 Boundaries

- **RB-4:** remains Standing. Checksum generation and verification are not checksum publication; GOV-021 records this release-boundary-specific judgment without rejecting the engineering evidence.
- **REQ-12214 / RB-10:** the Catalog's current canonical status is `implemented (engineering-complete), release-unverified`; its published-checksum condition remains unmet. RB-10 remains Standing with REQ-12214 as its only constituent. No evidence supports promotion to release-verified or fully implemented.
- **RB-11:** its original literal criterion is the absence of push, tag, or GitHub Release authorization. No authorization, push, tag, GitHub Release, or publication was observed. This review does not create any of them.

## 7. RR-002 and RR-003 Sequencing

RR-002 remains byte-unchanged and records a historical **Not Ready** decision. ET-076 did not edit or reopen it. A future readiness reassessment must use a new RR, not modify RR-002.

**Sequencing judgment: appropriate / recommended.** A separately authorized, fresh-baseline RR-003-style re-evaluation may occur before publication and may legitimately conclude Not Ready. This is a recommendation only; it neither creates RR-003 nor resolves its then-current evidence. The ET-073/ET-074 evidence-citation gap in the Catalog/Matrix remains a disclosed, non-blocking GOV-sequencing question, consistent with IR-121; it does not invalidate a future evaluation but must be rechecked and disclosed.

## 8. Scope-Creep and Evidence-Overclaim Review

ET-076 changed only its Work Order, Execution Record, and session-level IR-126. It did not edit production code, tests, ADRs, the Catalog, Matrix, checklist, RR-002, release artifacts, or a successor RR/GOV document. It did not discharge or reinterpret RB-4, RB-9, RB-10, or RB-11; it did not claim release readiness, publication authorization, or publication. The review finds no scope violation or evidence overclaim requiring remediation.

## 9. Fresh Validation

`git diff --check` and the cached equivalent passed. Two attempts to run the full pytest suite in this environment were blocked by Windows access-denied errors while pytest enumerated its temporary base directory (`C:\\tmp\\pytest-of-林豐穎` and then the review-created local basetemp). The first attempt reached **445 passed, 6 skipped, 2 warnings, 121 errors**; the errors are all rooted in pytest temporary-directory access, not a test assertion. The local temporary directory was removed, and no tracked drift resulted. This environment limitation is an Observation only because ET-076 changed no executable content and its cited 565-pass result is historical evidence, not reasserted here as a fresh pass.

## 10. Findings

| ID | Finding | Severity |
|---|---|---|
| O-1 | RB-9's direct RR-002 mapping is D12 plus the overall Gate Decision; A–H apply through that aggregate decision, not as literal D12 children. | Observation |
| O-2 | Catalog/Matrix citations have not yet reconciled ET-073/ET-074's superseding artifact/checksum evidence. IR-121 classifies the gap as informational and non-blocking; any future RR must recheck and disclose it. | Observation |
| O-3 | Fresh full-suite execution is prevented by pytest temporary-directory permissions in this environment. | Observation |

No Blocking, Major, or Minor nonconformance was found. No remediation is required for ET-076 itself.

## 11. Final Review Decision

```
Approved with Observation
```

ET-076's RB-9 origin reconstruction, controlling scope (with the §3 qualification), dependency direction, pre-publication evaluation boundary, REQ-12214 interpretation, RR-002 preservation, and RR-003 sequencing recommendation are supported by repository evidence. RB-9 remains Standing; no discharge, release authorization, or release publication follows from this decision.

## Explicit Non-Actions

No push, tag creation or push, GitHub Release, release-asset upload, checksum publication, external publication, or remote mutation was performed. `wheelhouse/` was not added or modified.

## Traceability

ET-076 Work Order and Execution Record; IR-126; IR-058 §23; ADR-0012 D12; RCR-007 REQ-12214; `spec/governance/release-readiness-checklist.md`; RR-002 and IR-107; GOV-021 through GOV-027; IR-121 and IR-125; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; ET-070, ET-073, and ET-074 evidence records.
