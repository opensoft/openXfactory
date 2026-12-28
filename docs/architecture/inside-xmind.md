# Inside xMind

Status: draft
Kind: reference
Repository context: openXfactory

This is a proposal. The two adapters do not exist yet. They would let xMind change its
approval service or its AI reviewers without changing its teams, policies or records.

```mermaid
flowchart TB
    accTitle: Inside xMind with two proposed adapters
    accDescr: The management teams set policy and xMesh sends requests. Both reach the approval service through one adapter. Hermes provides that service today and keeps the records. It sends evidence to AI reviewers through a second adapter and gets signed opinions back. Claude Code provides the reviewers today, in testing. In the proposal, each reviewer runs as a separate Foundry job.
    mesh["xMesh<br/>Requests and decisions"]
    subgraph mind["xMind"]
        teams["Management teams<br/>Domain, Tenant, Subject<br/>in use"]
        subgraph approve["Approval service · decides by policy"]
            aport["Approval adapter<br/>proposed"]
            hermes["Hermes<br/>Our service today<br/>in use"]
            anext["Another service<br/>later"]
        end
        records["Policies and records<br/>Kept through any swap<br/>in use"]
        subgraph review["AI reviewers · advise only"]
            rport["Reviewer adapter<br/>proposed"]
            seats["Claude Code<br/>Current reviewer<br/>testing"]
            rnext["Another engine<br/>later"]
        end
    end
    foundry["The Foundry<br/>Runs one job per reviewer<br/>draft"]
    mesh <-->|Request, decision| aport
    teams -->|Policy, human approval| aport
    aport --> hermes
    aport -.-> anext
    hermes <--> records
    hermes <-->|Evidence, signed opinion| rport
    rport --- seats
    rport -.- rnext
    seats -->|Runs on| foundry
    rnext -.-> foundry
    class teams,hermes,records use
    class seats test
    class aport,rport,foundry draft
    class anext,rnext plan
    class mesh out
    click mesh href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmesh.md" "Open: Inside xMesh"
    click teams href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/management-teams.md" "Open: The management teams"
    click aport href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    click hermes href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    click records href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    click foundry href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style mind fill:#fafafa,stroke:#999999,color:#333333
    style approve fill:#ffffff,stroke:#999999,color:#333333
    style review fill:#ffffff,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **Reviewers advise.** An opinion counts only after the approval service checks its
  signature and the policy.
- **Reviews do not use the Foundry today.** A GitHub workflow starts Claude Code once for
  each reviewer. The proposal makes each review a Foundry job.
- **One approval service is active at a time.** A replacement first runs alongside it
  without deciding anything. Its adapter is a small translator, not an extra server.
- **Records move with the job.** The active service can export them all, unchanged, for the
  next one.
- **Failure means wait.** If either part is unavailable, nothing is approved by default.

[All diagrams](README.md) · Next: [The management teams](management-teams.md)
