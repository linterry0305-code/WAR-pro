# EDS-001 Runtime Boundary Standard

## Required runtime boundary checklist

Every ET and IR SHALL explicitly state whether it adds or modifies any of these:

| Capability | Default status unless explicitly authorized |
|---|---|
| AI / LLM | Prohibited |
| Decision / Recommendation / Scoring | Prohibited |
| Repository / Search | Prohibited |
| Scheduler / Background Job | Prohibited |
| Database / Cache | Prohibited |
| Network Call / Crawler / External API | Prohibited |

## Verification

The Completion Report SHALL identify the runtime boundary check command or inspection method and its result. Text that merely mentions a prohibited capability is not a violation; imports, calls, dependencies, or executable behavior are the review target.

## Traceability

EDS-RUNTIME-001.
