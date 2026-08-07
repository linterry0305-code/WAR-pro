---
status: DRAFT — UNPUBLISHED
note: >
  This is draft-only text prepared by ET-070 (Checksum Generation and
  Publication Preparation) per ET-068 §4.14/§4.16. It is NOT part of any
  GitHub Release, has NOT been uploaded or published anywhere, and does not
  itself authorize or perform publication. A future, separately authorized
  Release Notes/Declaration work item may incorporate or supersede this text.
---

# WAR Pro v0.3.0 — Checksum Verification (Draft)

## Release Artifact

Download **`WAR-Pro-v0.3.0-windows-x64.zip`**. This is the canonical, distributed
form of the v0.3.0 Windows Desktop MVP. Extract it and run `WAR Pro.exe` from
inside the extracted `WAR Pro\` folder.

## SHA-256 Checksums

```
6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba  WAR-Pro-v0.3.0-windows-x64.zip
50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313  WAR Pro.exe
```

(Also published as `WAR-Pro-v0.3.0-SHA256SUMS.txt`.)

## How to Verify

**Automated** (Git Bash, WSL, or any environment with coreutils): place the
downloaded ZIP (and, if separately obtained, the extracted `WAR Pro.exe`)
alongside `WAR-Pro-v0.3.0-SHA256SUMS.txt`, then run:

```
sha256sum -c WAR-Pro-v0.3.0-SHA256SUMS.txt
```

A matching result reports `OK` for both lines.

**Manual** (PowerShell):

```
Get-FileHash -Algorithm SHA256 WAR-Pro-v0.3.0-windows-x64.zip
```

or (Command Prompt):

```
certutil -hashfile WAR-Pro-v0.3.0-windows-x64.zip SHA256
```

Compare the resulting hex string, case-insensitively, against the value published
above.

## Unsigned Binary Disclosure

This binary is **not code-signed**. Windows SmartScreen may warn on first run
("Windows protected your PC" → "More info" → "Run anyway"). See
`docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` for the full
disclosure. No auto-update mechanism exists; the checksum above is the sole
supported means of verifying the download.

## Status

This checksum and artifact are **release candidate evidence**, independently
re-verified against the frozen build produced by ET-069 (build) and reviewed by
IR-097 (organization-independent). Publication of this artifact to a GitHub
Release — including creation of the corresponding `v0.3.0` tag — is a separate,
later, explicitly authorized action, not performed by this draft or by ET-070.
