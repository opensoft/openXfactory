# The worker lanes

Status: draft
Kind: reference
Repository context: openXfactory

A worker lane is a GitHub workflow that sends one task to an agent on our own runner. Lanes
do agent work until the Foundry can.

```mermaid
flowchart TB
    accTitle: The worker lanes
    accDescr: A parent GitHub workflow checks the request and seals the inputs into a bundle. A worker on our own runner validates the bundle, runs one agent with limited rights and uploads only its output. The parent checks that output before anyone uses it. Coding, review and document lanes share this shape. The plan is to move them to the Foundry.
    request["Approved request"]
    subgraph lane["One worker lane"]
        parent["Parent workflow<br/>Checks and seals inputs<br/>testing"]
        worker["Worker on our runner<br/>Checks the bundle<br/>testing"]
        agent["One agent run<br/>Limited rights<br/>testing"]
        output["Output only<br/>Patch, review or report<br/>testing"]
    end
    checks["GitHub checks<br/>Before any merge<br/>in use"]
    foundry["The Foundry<br/>Later home for lanes<br/>draft"]
    request --> parent
    parent -->|Sealed bundle| worker
    worker --> agent
    agent --> output
    output -->|Checked by parent| checks
    agent -.->|Moves over time| foundry
    class checks use
    class parent,worker,agent,output test
    class foundry draft
    class request out
    click request href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    click checks href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/workflow-gates.md" "Open: The workflow gates"
    click foundry href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style lane fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

| Lane | What the agent returns |
| --- | --- |
| **Coding** | A patch and a task result |
| **Review** | A written review |
| **Documents** | Findings about gaps, conflicts and missing entries |
| **Ideas** | Suggestions for where a new idea belongs |

- **The worker gets a sealed bundle.** It checks where the bundle came from before it starts.
- **The agent cannot merge its own work.** It hands back a file, and other checks decide.
- **One lane runs one task.** The runner's workspace is cleared afterwards.
- **Lanes are expected to move to the Foundry** one at a time, once it can run them.

[All diagrams](README.md)
