# EDS-001 Validation Standard

## Mandatory validation considerations

| Area | Requirement |
|---|---|
| Schema | A new or changed contract SHALL parse and be structurally checked. |
| Contract | Inputs and outputs SHALL conform to their approved contract. |
| Compatibility | Existing compatible versions SHALL retain declared behavior. |
| Hash consistency | Canonical facts with equivalent key ordering SHALL preserve identity hash. |
| Determinism | Equal inputs and declared timestamps SHALL produce equal outputs. |
| Fail closed | Invalid, incompatible, or unproven contract state SHALL not yield a valid artifact. |

## Constraints

Validation SHALL consume existing authoritative rules where they exist; it MUST NOT create a second interpretation of the same contract.

## Traceability

EDS-VAL-001.
