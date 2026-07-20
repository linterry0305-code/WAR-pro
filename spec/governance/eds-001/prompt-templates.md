# EDS-001 Prompt Templates

## ET authorization prompt

```text
WAR Pro <ET-ID> — <Title>
Objective: <one responsibility>
Architecture boundary: <allowed dependencies; forbidden dependencies>
Required work: <authorized work only>
Runtime boundary: <explicit prohibited capabilities>
Deliverables: <files and reports>
Definition of Done: <testable evidence>
```

## IR review prompt

```text
WAR Pro <IR-ID> — <ET-ID> Review
Review the submitted Completion Report, tests, traceability, architecture impact,
backward compatibility, runtime boundary result, and open risks.
Return: Approved / Hold / Rejected with evidence-based findings.
Do not authorize scope beyond <ET-ID>.
```

## Architecture / Product review prompt

```text
WAR Pro Review — <ID>
Decision required: <specific boundary or product question>
Evidence: <documents / tests / contracts>
Constraints: do not create an ET, modify architecture, or add capability unless explicitly authorized.
Return: decision, rationale, affected artifacts, and follow-up authorization state.
```

## Traceability

EDS-PROMPT-001.
