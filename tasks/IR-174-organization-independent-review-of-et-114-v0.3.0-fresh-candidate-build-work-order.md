<!-- successor-policy-canonical-verdict/v1
document-type: organization-independent-review
verdict: Approved with Observation
-->

# IR-174 Organization-Independent Review of ET-114 v0.3.0 Fresh Candidate-Build Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md`, introduced by commit `f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2` |
| Reviewed-object parent | `edc74af770ff8caa6371535fce778b0e0316c37e` (Candidate `C`) |
| Commit subject | `docs(et-114): bind v0.3.0 fresh candidate build` |
| Formal verdict | Approved with Observation |

## Independence gate

This review began in a brand-new Claude Code session with no prior transcript, memory, or referenced conversation concerning ET-114, WAR Pro, or this repository. All six independence questions are answered from the reviewer's actual state, not from any material supplied in the review request:

1. Did the reviewer author ET-114? **No.**
2. Did the reviewer design/implement the candidate source or packaging remediation ET-114 references? **No.**
3. Did the reviewer participate in any build/frozen smoke for the ET-114 candidate artifact? **No.**
4. Did the reviewer create any ET-114-related Git commit? **No.**
5. Does the reviewer have transcript continuity, referenced-conversation content, or prior-session judgment about ET-114? **No.**
6. Has the reviewer previously approved or rejected ET-114? **No.**

Gate passed. The user-supplied SHA and "expected IR-174" identifier were treated only as unverified hints, not as fact, until independently re-derived below.

## Fresh repository baseline

Fresh-derived directly from Git, prior to reading ET-114's substantive content:

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`
- Branch: `main`
- Pre-review `HEAD`: `f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2`
- `HEAD` parent: `edc74af770ff8caa6371535fce778b0e0316c37e`
- `HEAD` tree: `6432d24a0c7e1e888ab13b457a77bc57fb24e3b6`
- `git status --short`: no staged or unstaged changes to any tracked file; only untracked (`??`) paths (historical `ET-091`–`ET-103` work orders/execution records, `evidence/et-091`…`et-103`, `.et096/`, `.et103/`, `packaging-preflight-20260817/`, `wheelhouse/`, `tasks/IR-147-…`, `tasks/IR-156-…`). No tracked drift exists, so the Phase 1 STOP condition does not apply.
- `git diff --check` and `git diff --cached --check`: both pass with no output.
- `origin/main` (`e8e906ec94ffb15f0606f0400c67a2b3685e8c35`) is 158 commits behind local `HEAD` and 0 ahead — local `main` is unpublished-ahead only, no divergence.
- Local tags: `v0.1.0`, `v0.2.0` — neither relevant to this candidate-build-only Work Order.
- A first read of `git ls-files "tasks/IR-*"` alongside a separate `ls tasks/` produced an apparent contradiction (`IR-147`/`IR-156` looked simultaneously tracked and untracked). This was a reviewer transcription error merging two different command outputs, not a repository condition. It was independently corrected with `git cat-file -e HEAD:<path>`, which proves both paths are absent from `HEAD` and exist only as untracked working-tree files.

## ET-114 / Candidate C binding verification

- `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md` exists and is reachable from `main`.
- Introducing (and only) commit: `f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2`, parent `edc74af770ff8caa6371535fce778b0e0316c37e`, subject `docs(et-114): bind v0.3.0 fresh candidate build`. `git show --stat` on this commit shows exactly one file changed (101 insertions, 0 deletions) — a pure documentation commit with no candidate-source, spec, or packaging-hook change.
- Candidate `C` = `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2`. Independently confirmed by `git log`/`git rev-parse` (subject `fix(packaging): bypass Tcl/Tk ZipFS runtime hook`, dated 2026-08-17 15:39:42+08:00) — both match ET-114's claim.
- `C` is exactly `HEAD^` (`git merge-base --is-ancestor` and direct SHA comparison both confirm), i.e. `C` is chronologically and structurally prior to, and the immediate parent of, the ET-114 commit itself. No retroactive or self-referential designation is possible: `C` cannot depend on a future state of the Work Order that names it.
- `git diff --stat C..HEAD` shows only the ET-114 file addition — the Work Order commit changed no artifact-affecting input relative to `C`.
- Section 3 artifact-affecting bindings, independently re-derived from the `C` tree and local filesystem and compared byte-for-byte against ET-114's table:

  | Binding | ET-114 claim | Independently derived | Match |
  | --- | --- | --- | --- |
  | `pyproject.toml` blob | `c7f20b57e185916117b6883abaf315dec25264b4` | `c7f20b57e185916117b6883abaf315dec25264b4` (contains `version = "0.3.0"`) | Yes |
  | `desktop_app.spec` blob | `a9eeaae677567d44d61f8464c517239bce03a5ef` | `a9eeaae677567d44d61f8464c517239bce03a5ef` | Yes |
  | `packaging_hooks/rthooks.dat` blob | `af8d9e9167f8209b19d1d67c6651a4217d87c4c1` | `af8d9e9167f8209b19d1d67c6651a4217d87c4c1` | Yes |
  | `packaging_hooks/rthooks/pyi_rth__tkinter_zipfs.py` blob | `778ebc9c307d42d0524d870678b7c76ceeba3a48` | `778ebc9c307d42d0524d870678b7c76ceeba3a48` | Yes |
  | `config/` tracked set | exactly 4 named files | `git ls-tree C -- config/` returns exactly those 4 files, no more, no fewer | Yes |
  | Candidate A interpreter SHA-256 | `4942B86A6597E5AEE0128DAA00050ED79BC21F6E709A78EB19CBFEB0C2F39AC9` | `4942b86a6597e5aee0128daa00050ed79bc21f6e709a78eb19cbfeb0c2f39ac9` (file exists at the named path) | Yes (case-insensitive) |
  | `requirements-build-tools-hashed.txt` SHA-256 | `09CFFA99…FFED0B` | `09cffa99…ffed0b` | Yes |
  | `wheel-manifest.json` SHA-256 | `AFF25BA0…787FB3EC` | `aff25ba0…787fb3ec` | Yes |

  Interpreter execution itself was not performed (out of scope for a review session and explicitly prohibited pending Approval); identity was checked only by hashing the on-disk file, not by running it.
- Historical-artifact isolation: `frozen-build-smoke-20260817-attempt1/` exists on disk but is `git`-ignored (`git status --ignored` shows `!!`) and untracked — it structurally cannot be swept into a canonical evidence commit, reinforcing (not merely asserting) ET-114 §4's non-retroactivity rule.
- No `evidence/et-114/` directory and no `tasks/ET-114-…-execution-record.md` exist yet — confirms no build/smoke has been executed under this Work Order, so this review is genuinely pre-execution, not a post-hoc rubber stamp.
- `IR-174`, `GOV-029`, and `RR-005` are independently confirmed unoccupied: no tracked or untracked file at any of those paths, and no blob at those paths in `HEAD` (`git ls-files`, `git cat-file -e HEAD:<path>`). The highest existing tracked IR is `IR-173`. No document-ID collision exists.
- Governance cross-check: `REQ-12201..12222` (the range containing `REQ-12214`) and `RB-4`, `RB-9`, `RB-10`, `RB-11` were checked against `spec/governance/traceability-matrix.md`, the repository's authoritative traceability document. Every located occurrence of `RB-4`, `RB-9`, `RB-10`, and `RB-11` states them as `Standing`, and `RR-005` appears in the tracked corpus only as a not-yet-begun future item referenced by prior Work Orders/reviews — consistent with ET-114 §8's claim. This was a targeted cross-check against the authoritative ledger, not a full replay of the ~170-commit governance history behind every prior reconciliation (see Observations).

## Ranked findings

No substantive findings. Nothing located affects candidate immutability, exact-build determinism, artifact provenance, frozen-smoke binding, evidence admissibility, the release boundary, or governance authority.

ET-114's text independently satisfies, on direct reading against the Repository:

- **Candidate pre-binding (5A):** `C` is fixed, immutable, and pre-dates the Work Order commit; §§1–2 explicitly forbid substituting the Work Order commit or any future state for `C`.
- **Exact-build controls (5B):** §5 step 1 requires fresh re-verification, a detached isolated worktree pinned to `C`, and fail-closed treatment of any mismatch or tracked drift; §6 limits execution to exactly one build attempt and at most one smoke attempt, with no retry-driven provenance laundering.
- **Build provenance (5C):** §5 step 3 enumerates a provenance set (`C` SHA/tree, all §3 bindings, interpreter/toolchain identity, literal command, timestamps, stdout/stderr, exit code, bundle inventory, EXE path/size/SHA-256) that is sufficient to reverse-confirm the artifact came from `C`.
- **Frozen-smoke binding (5D):** §5 step 4 requires PID-bound HWND verification (explicitly rejecting a title-only match), exact-title check, `WM_CLOSE`, exit code `0`, captured stdout/stderr, and a residual-process check — matching the review checklist's minimum requirements.
- **Evidence persistence (5E):** §5 step 5 designates `evidence/et-114/` (matching the established, precedent-consistent pattern of `evidence/et-091`…`et-103`) as the repository-authorized location, with the execution record (a tracked file) required to identify and repeat the binding — durably anchoring untracked raw evidence via a tracked pointer, consistent with how prior ET/IR cycles in this repository have handled binary/log evidence.
- **Historical-artifact isolation (5F):** §4 explicitly forbids promoting `frozen-build-smoke-20260817-attempt1` to canonical status; its git-ignored/untracked state independently reinforces this.
- **Release boundary (5G):** §7 explicitly prohibits ZIP creation, signing, checksum publication, release notes, readiness review, blocker discharge, tag, push, GitHub Release, and any release authorization; §8 correctly states the current governance state (RB-4/9/10/11 Standing, RR-005 not begun) without altering it — independently confirmed against the traceability matrix above.
- **Governance integrity (5H):** No self-referential future SHA (`C` is a fixed, already-existing parent commit, not the Work Order's own future state); no self-authorization (§1 explicitly requires an external `Approved`/`Approved with Observation` verdict before any execution, and states the Work Order "is not its own review"); a clear successor boundary (only the bounded §5 actions, only after Approval); no ID collision (independently verified); no circular dependency (build is not a precondition for the Work Order's own validity, and this review did not need to execute anything to evaluate it); no evidence requirement that is infeasible on Windows/PowerShell/PyInstaller/Git (PID/HWND checks, SHA-256 hashing, and PowerShell invocation are all realistic); a defined failure path (§6: stop, preserve raw output, write a bounded record, seek a new Work Order); and §1 requires review/execution session separation without imposing an unauthorized "zero prior project knowledge" bar beyond what this Repository's own precedent (the IR-172/IR-173 chain) already establishes.

## Verdict

**Approved with Observation.**

## Observations

1. The RB-4/9/10/11 and REQ-12214 cross-check above was a targeted verification against the authoritative `spec/governance/traceability-matrix.md`, not a full re-derivation of every one of the ~170 prior ET/IR/GOV commits that produced that ledger's current state. This is disclosed for honesty; it does not, on the evidence located, contradict ET-114 §8.
2. The reviewer's own first-pass reading of `git ls-files` output momentarily misidentified two untracked files (`IR-147`, `IR-156`) as tracked; this was a reviewer transcription artifact, independently caught and corrected within this same review using `git cat-file -e`, and does not reflect any actual repository inconsistency.

Neither observation is blocking.

## IR-174 path

`tasks/IR-174-organization-independent-review-of-et-114-v0.3.0-fresh-candidate-build-work-order.md`

## Review commit

Recorded after this file is committed (see below): exactly one local commit adding only this path, parented on the pre-review `HEAD` (`f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2`).

## ET-114 execution authorization

**Authorized next** — for a separately appropriate execution session, not this review session.

## Next minimum step

A new, independent execution session freshly re-verifies this repository's state and then carries out exactly the bounded §5 sequence of ET-114 (one detached-worktree build, then — only on a PASS — one PID-bound frozen smoke), persisting evidence under `evidence/et-114/` and `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md`.

## Explicitly Not Performed

This session did not perform: the ET-114 candidate build; any PyInstaller invocation; any frozen smoke; any release ZIP; any tag; any push; any GitHub Release; any publication; any blocker discharge; any release authorization; any modification to ET-114, the candidate source, `desktop_app.spec`, packaging hooks, runtime code, tests, or release documents; and no execution of the Candidate A interpreter (identity was checked only by file hashing).

---

**IR-174 APPROVED — ET-114 CANDIDATE BUILD EXECUTION NEXT**
