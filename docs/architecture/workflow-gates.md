# The workflow gates

Status: draft
Kind: reference
Repository context: openXfactory

A gate is a check that can stop work. Every job passes one before it starts and another
before its result is used.

```mermaid
flowchart TB
    accTitle: The workflow gates
    accDescr: xMind sends an approved job in one shared format. The start gate checks approval and scope, then xMuscle does the work. The result gate checks the tests and evidence before xMind records an outcome. A failed gate stops the job. For code changes, GitHub checks are the gates in daily use.
    mind["xMind<br/>Approves the job"]
    subgraph gates["Workflow gates · <a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmesh.md' target='_parent'>xMesh</a>"]
        envelope["Job envelope<br/>One shared format<br/>rules agreed"]
        start["Start gate<br/>Approved and in scope?<br/>rules agreed"]
        result["Result gate<br/>Checked, with evidence?<br/>rules agreed"]
        github["GitHub checks<br/>Gates for code changes<br/>in use"]
    end
    muscle["xMuscle<br/>Does the work"]
    stop["Stop and report"]
    outcome["xMind<br/>Records the outcome"]
    mind --> envelope --> start
    start -->|Pass| muscle
    muscle -->|Result| result
    muscle -->|Code change| github
    result -->|Pass| outcome
    github -->|Pass| outcome
    start -.->|Fail| stop
    result -.->|Fail| stop
    github -.->|Fail| stop
    class github use
    class envelope,start,result draft
    class mind,muscle,stop,outcome out
    click mind href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md" "Open: Inside xMind"
    click muscle href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmuscle.md" "Open: Inside xMuscle"
    click outcome href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style gates fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **The envelope is the same for every factory.** It says what the job is, who approved it
  and what must come back. A domain can add stricter rules.
- **Each gate names its owner and what it blocks.** A failed gate cannot be skipped by the
  worker it is checking.
- **GitHub checks are the gates used every day.** They decide whether a code change may
  merge.
- **A passed gate is not an approval.** xMind still decides whether to use the result.

The rules are in the [workflow gate contract](../../openspec/specs/workflow-gate-contract/spec.md)
and the [job envelope](../../openspec/specs/neutral-job-envelope/spec.md) specifications.

[All diagrams](README.md) · Next: [The Memory Gateway](memory-gateway.md)
