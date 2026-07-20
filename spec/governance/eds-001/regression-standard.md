# EDS-001 Regression Standard

## Required regression evidence

Every implementation ET SHALL provide:

1. Focused tests for its new behavior.
2. Full existing test-suite results.
3. Architecture and runtime boundary verification.
4. Backward-compatibility statement tied to actual changed artifacts.

## Approval rule

New focused tests do not replace full regression. A passing focused suite with a failing existing suite is not eligible for IR approval.

## Traceability

EDS-REG-001.
