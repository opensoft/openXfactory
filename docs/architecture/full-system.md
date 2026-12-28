# The full system

Status: draft
Kind: reference
Repository context: openXfactory

The factories decide what they need. xMind manages the work, xMesh connects everyone and controls how work moves, and xMuscle does the work.

```mermaid
flowchart TB
    accTitle: The full xFactory system
    accDescr: Domain factories use xMind, which runs on Hermes today, to decide and approve work. xMesh carries conversations, contracts and memory. Approved jobs go to xMuscle, where the Foundry or another engine runs them.
    factory["Domain factories<br/>codeXfactory and others"]
    subgraph mind["<a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md' target='_parent'>xMind</a> · decides"]
        teams["Management teams<br/>Policy and approvals<br/>Hermes today · in use"]
    end
    subgraph mesh["<a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmesh.md' target='_parent'>xMesh</a> · connects"]
        agent["openAgent<br/>Sessions, rooms, IDs<br/>testing"]
        gates["Workflow gates<br/>Contracts and evidence<br/>in use"]
        memory["Memory Gateway<br/>Controls sharing<br/>rules agreed"]
    end
    subgraph muscle["<a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmuscle.md' target='_parent'>xMuscle</a> · does the work"]
        foundry["The Foundry<br/>Managed machines<br/>draft"]
        other["Other engines<br/>and services"]
    end
    factory --> teams
    teams <-->|Discussion| agent
    teams <-->|Decisions| gates
    teams <-->|Lessons| memory
    gates <-->|Jobs, results| foundry
    gates <-->|Requests, replies| other
    class teams,gates use
    class agent test
    class memory,foundry draft
    class factory,other out
    click teams href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/management-teams.md" "Open: The management teams"
    click agent href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/openagent.md" "Open: Inside openAgent"
    click gates href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/workflow-gates.md" "Open: The workflow gates"
    click memory href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/memory-gateway.md" "Open: The Memory Gateway"
    click foundry href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click other href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmuscle.md" "Open: Inside xMuscle"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style mind fill:#fafafa,stroke:#999999,color:#333333
    style mesh fill:#fafafa,stroke:#999999,color:#333333
    style muscle fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **Messages do not start work.** A conversation in openAgent can lead to a request, but only an approved job reaches xMuscle.
- **openAgent has three planned parts:** agentTower routes sessions, agentRooms holds conversations, and an ID registry records agent identities. The registry is a draft.
- **Hermes is today's engine for xMind.** The teams, their rules and their records belong to
  xMind. The aim is to replace the engine without changing them. The connection that would
  allow this is not designed yet.
- **The Foundry is one choice in xMuscle.** Another approved engine can do a job without it.

[All diagrams](README.md) · Next: [Which repo owns what](repo-map.md)
