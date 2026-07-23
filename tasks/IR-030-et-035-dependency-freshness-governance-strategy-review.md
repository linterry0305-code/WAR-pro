# IR-030 Review Package - ET-035 Dependency Freshness Governance Strategy

| Metadata | Value |
|---|---|
| Review | IR-030 |
| Task | ET-035 |
| Status | Approved - ET-035 Closed |
| Evidence baseline | `b7ee9d3` plus ET-035 documentation |

| # | Check | Verdict |
|---|---|---|
| 1 | Separates freshness from vulnerability, integrity, compatibility, and upgrade approval | Pass |
| 2 | Offline mode requires pre-existing approved metadata with provenance, timestamp, and digest | Pass |
| 3 | Online mode is official PyPI only and requires per-run limited-disclosure authorization | Pass |
| 4 | `pip list --outdated` has no implicit authorization | Pass |
| 5 | Per-package evidence, classifications, retention boundaries, and prohibited data are explicit | Pass |
| 6 | Newer-version evaluation is distinct from approval to update | Pass |
| 7 | Separate implementation-ET and ADR/RCR triggers are explicit | Pass |
| 8 | No query, install, download, upgrade, runtime, dependency, requirement, wheelhouse, CI, remote, `.gitignore`, or source change occurred | Pass |
| 9 | Full regression, `pip check`, and diff hygiene pass | Pass |

## Decision

IR-030 is Approved. ET-035 is Closed. The strategy governs a future evidence-only freshness check but does not authorize an online query, metadata acquisition, or dependency update.