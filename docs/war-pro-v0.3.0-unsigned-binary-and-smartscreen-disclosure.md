# WAR Pro v0.3.0 — Unsigned Binary and Windows SmartScreen Disclosure

## 1. Document Metadata

| Field | Value |
|---|---|
| Status | Draft — user-facing safety disclosure, prepared ahead of any v0.3.0 release |
| Date | 2026-08-04 |
| Prepared under | `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md` |
| Satisfies | REQ-12217 (`tasks/RCR-007-windows-desktop-mvp-authorization.md`) |
| Relates to | Release Blocker RB-8 (`tasks/IR-058-gov-010-independent-governance-closure-review.md` §23) |
| Related decision | ADR-0012 D5 (`adr/ADR-0012-windows-desktop-mvp-architecture.md`) |

## 2. Purpose and Scope

This document discloses, ahead of any WAR Pro v0.3.0 binary release, that the v0.3.0 Desktop MVP release binary/zip is **not code-signed**, and explains what that means for a user running it on Windows.

This document is user-facing safety guidance only. It is **not** a Release Notes document, **not** a Release Declaration, **not** a code-signing certificate, **not** a SHA-256 checksum, and **not** a statement that v0.3.0 is release-ready. Section 6 states explicitly what remains outstanding.

## 3. Known Facts

- The WAR Pro v0.3.0 Desktop MVP binary/zip is **not code-signed** (ADR-0012 Decision D5). No code-signing certificate, publisher identity, or Microsoft-issued signature exists for it.
- Because it is unsigned, **Windows may show a Microsoft Defender SmartScreen warning** the first time a user runs it (commonly under a heading such as "Windows protected your PC").
- **A SmartScreen warning is a heuristic reputation signal, not a virus-scan verdict.** Seeing one does **not** mean the binary has been confirmed malicious.
- **The reverse is equally true: no warning appearing, or a warning being dismissed, does not mean the binary has been confirmed safe.** Signing/reputation and actual safety are two different things. This binary currently has neither an established publisher signature nor accumulated SmartScreen reputation, so its unsigned status does not by itself indicate danger — but it also does not indicate the absence of any.
- A user must independently confirm the source of any copy before deciding whether to run it. This document does not, and cannot, make that determination on the user's behalf.

## 4. User Safety Guidance

1. **Obtain the binary/zip only from WAR Pro's official, verified release source.** As of this document's date, no v0.3.0 tag or GitHub Release has been created (`git tag --list` shows only `v0.1.0` and `v0.2.0`); when a v0.3.0 release is published, its official asset location is the Releases page of this project's own GitHub repository — see Section 7.
2. **Do not run a copy received through an unsolicited email, an instant-messaging link, or a third-party download site**, even if it claims to be WAR Pro. Attackers commonly repackage legitimate-looking installers.
3. **If you cannot confirm where a copy came from, cancel.** Close the installer, dialog, or window rather than proceeding on a file whose origin you are unsure of.
4. **The exact SmartScreen screen you see may differ.** Its wording, layout, and available options can vary by Windows version, display language, and your organization's own security policy. This document does not claim Windows will show one fixed, universal screen.
5. **This document does not recommend, and does not instruct, disabling SmartScreen, Microsoft Defender, or any other protection** — in whole or in part — to make a warning disappear.
6. **This document does not provide, and no WAR Pro record currently provides, any method for bypassing an organization's or employer's own security policy.** If your workplace's policy blocks the binary, that policy decision is outside this document's scope; consult your own IT/security team.
7. **No SHA-256 checksum for v0.3.0 exists yet** (Release Blocker RB-4 / REQ-12214 remain Standing / Not implemented as of this document's date — see Section 6). If and when a checksum is published in a future release, compare it against your downloaded file's checksum before running the file. This document does not state, imply, or fabricate any checksum value now.
8. **This disclosure does not replace or substitute** the offline security/dependency review (RB-6 / REQ-12216), the Software Bill of Materials (RB-7), or the formal v0.3.0 Release Gate (RB-9). All three remain separately required and are Standing as of this document's date; none of them is satisfied by this document.

## 5. What This Document Explicitly Does Not Claim

- Does **not** state that Windows will display any one specific, fixed SmartScreen screen.
- Does **not** state that clicking "Run anyway" (or any equivalent control) is safe.
- Does **not** recommend disabling SmartScreen, Defender, or any other protection.
- Does **not** describe any way to bypass an organization's own security policy.
- Does **not** assert a SHA-256 checksum, a download URL for a v0.3.0 asset, a code-signing certificate, or a publisher identity that does not currently exist in this Repository.
- Does **not** claim a completed security audit or a completed SBOM for v0.3.0.
- Does **not** claim v0.3.0 has been formally released, tagged, or published as a GitHub Release.
- Does **not** cite any support, contact, or reporting channel beyond what is independently verifiable from this Repository (Section 7).

## 6. Scope Boundary — What This Disclosure Does Not Do

- Does **not** introduce, authorize, or schedule code signing for v0.3.0.
- Does **not** discharge RB-4 (SHA-256 checksum), RB-6 (offline security review), RB-7 (SBOM), RB-9 (Release Gate discharge), RB-10 (the REQ-12214/12216/12217 aggregate), RB-11 (push/tag/GitHub Release authorization), or RB-12 (engineering work).
- Does **not** represent or imply that WAR Pro v0.3.0 is release-ready. As of this document's date, `spec/governance/traceability-matrix.md` records "v0.3.0 remains not release-ready" verbatim, and this document changes nothing about that.
- Whether Release Blocker **RB-8 itself** may be recorded Discharged is a governance determination reserved to a future GOV reconciliation cycle, independent of this document's own authoring session. This document is the disclosure artifact that reconciliation would evaluate; it is not itself that determination.

## 7. Support and Reporting

If you have concerns about the authenticity of a copy of WAR Pro, or wish to report a suspected impersonation or a security concern, use the Issues feature of this project's official GitHub repository:

`https://github.com/linterry0305-code/WAR-pro/issues`

This is the only support or reporting channel independently verifiable from this Repository's own `git remote -v` output at the time of writing. No email address, ticketing system, or other contact channel is documented anywhere in this Repository, and none is asserted here.

## 8. Relationship to REQ-12217 and RB-8

| Item | Text (verbatim from its authoritative source) | Status as of this document's date |
|---|---|---|
| REQ-12217 | "The v0.3.0 Release Notes/Declaration SHALL disclose that the binary is unsigned and that Windows SmartScreen may warn on first run; neither document SHALL claim the binary is signed or has acquired SmartScreen reputation." (`tasks/RCR-007-windows-desktop-mvp-authorization.md`) | Not implemented, per `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` (both last reconciled by GOV-018, independently confirmed unmodified by IR-084). This document is new evidence offered toward that Requirement; it does not itself edit the Catalog or Matrix. |
| RB-8 | "Unsigned-binary / SmartScreen user disclosure" (`tasks/IR-058-gov-010-independent-governance-closure-review.md` §23) | Standing — independently reconfirmed by `tasks/GOV-018-...-execution-record.md` §7 and `tasks/IR-084-...md` §9, both dated 2026-08-03/2026-08-04, both stating no disclosure document existed anywhere in the Repository prior to this one. |

REQ-12217's own text requires this disclosure to live in the **v0.3.0 Release Notes/Declaration**. Neither of those documents exists yet (no v0.3.0 release has been prepared). This document is authored as a standalone disclosure so the required content exists and is reviewable now; a future, separately authorized v0.3.0 Release Notes/Declaration work item should incorporate or reference it, consistent with REQ-12217's literal wording. This document does not itself create, draft, or authorize a v0.3.0 Release Notes or Release Declaration document.

## Traceability

RCR-007 (Approved, unmodified) REQ-12217; ADR-0012 (Accepted, unmodified) D5; IR-058 §23 (unmodified) RB-8 original definition; GOV-018 (unmodified) and IR-084 (unmodified) — both independently reconfirming REQ-12217 Not implemented / RB-8 Standing as of 2026-08-03/2026-08-04; `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` (both unmodified by this document); `tasks/ET-065-unsigned-binary-and-windows-smartscreen-disclosure-work-order.md` and its Execution Record (this document's own authorization); RB-4, RB-6, RB-7, RB-9, RB-10, RB-11, RB-12, code signing, checksum publication, SBOM, Release Gate, push, tag, GitHub Release (**not started, not authorized, out of scope of this document**).
