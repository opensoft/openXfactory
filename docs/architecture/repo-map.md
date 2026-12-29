# Which repo owns what

Status: draft
Kind: reference
Repository context: openXfactory

Solid arrows show repositories mounted inside another. Dotted arrows show parts that a design uses without mounting them.

```mermaid
flowchart TB
    accTitle: Which repository owns what
    accDescr: xFactory mounts openXfactory, which mounts openXmind, openXmesh and openXmuscle. openXmuscle mounts openXfoundry. The Foundry design uses omniGate and openBot, and openBot uses safeBot and dangerBot. xMesh uses openAgent.
    x["xFactory<br/>Selects versions"]
    ref["openXfactory<br/>Shared rules and contracts"]
    mind["openXmind<br/>Management"]
    mesh["openXmesh<br/>Connections"]
    muscle["openXmuscle<br/>Execution"]
    foundry["openXfoundry<br/>Managed jobs"]
    agent["openAgent<br/>Rooms and IDs"]
    gate["omniGate<br/>Placement service<br/>not created"]
    bot["openBot<br/>Agent control"]
    safe["safeBot<br/>Standard sandbox"]
    danger["dangerBot<br/>Privileged sandbox"]
    x --> ref
    ref --> mind
    ref --> mesh
    ref --> muscle
    muscle --> foundry
    mesh -.-> agent
    foundry -.-> gate
    foundry -.-> bot
    bot -.-> safe
    bot -.-> danger
    class x,ref use
    class mind,mesh,muscle,foundry,agent,bot,safe,danger test
    class gate plan
    click x href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/full-system.md" "Open: The full system"
    click ref href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/full-system.md" "Open: The full system"
    click mind href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md" "Open: Inside xMind"
    click mesh href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmesh.md" "Open: Inside xMesh"
    click muscle href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmuscle.md" "Open: Inside xMuscle"
    click foundry href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click agent href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/openagent.md" "Open: Inside openAgent"
    click gate href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/omnigate.md" "Open: Inside omniGate"
    click bot href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-a-job.md" "Open: Inside a job"
    click safe href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/sandboxes.md" "Open: The sandboxes: safeBot and dangerBot"
    click danger href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/sandboxes.md" "Open: The sandboxes: safeBot and dangerBot"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

| To change | Go to |
| --- | --- |
| A rule or contract that several parts share | openXfactory |
| How one part behaves | That part's `-spec` repository |
| The code of one part | That part's `-code` repository |
| Which version of a part is selected | The repository that mounts it |
| A domain's own work, workers and approvals | That domain factory |

openXmind, openXmesh, openXmuscle, openXfoundry, openAgent and openBot each have a main
repository with a `-spec` and a `-code` repository inside it. In this diagram, blue means
the repository exists but its product is not in regular use. The
[ratified component layout](../../openspec/changes/split-factory-components/design.md)
sets the solid arrows. It mounts openXfactory's other dependencies too, which are left
out here.

[All diagrams](README.md) · Next: [Inside xMind](inside-xmind.md)
