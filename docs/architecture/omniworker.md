# An omniWorker and its parts

Status: draft
Kind: reference
Repository context: openXfactory

An omniWorker is a lasting worker while it is checked out for a job. This example uses Atlas, worker W-127. The whole worker layer is a draft.

```mermaid
flowchart TB
    accTitle: Where the parts of an omniWorker live
    accDescr: The ID registry in xMesh records who Atlas is, openWallet holds proof, and the factory keeps the worker record and skills. omniGate checks these before placing Atlas. Only the setup for one job goes to the omniNode. Proposed lessons return for review.
    subgraph mesh["xMesh"]
        registry["ID registry<br/>In openAgent<br/>draft"]
        memory["Memory Gateway<br/>Approved context<br/>rules agreed"]
    end
    wallet["openWallet<br/>Holds ID and main key<br/>draft for workers"]
    subgraph factory["Domain factory"]
        record["Atlas's record<br/>W-127 and lessons<br/>draft"]
        skills["Skill library<br/>Shared procedures<br/>draft"]
    end
    gate["omniGate<br/>Checks and places<br/>planned"]
    subgraph node["omniNode"]
        setup["Atlas on this job<br/>Agent, persona, skills<br/>draft"]
    end
    registry -->|Registered ID| gate
    wallet -->|Proof| gate
    record -->|Approval| gate
    skills -->|Versions| gate
    gate -->|One job| setup
    memory -->|Approved facts| setup
    setup -.->|Proposed lessons| record
    class registry,memory,wallet,record,skills,setup draft
    class gate plan
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style mesh fill:#fafafa,stroke:#999999,color:#333333
    style factory fill:#fafafa,stroke:#999999,color:#333333
    style node fill:#fafafa,stroke:#999999,color:#333333
```

[What the colors mean](README.md#status-labels)

| Part | Where it stays |
| --- | --- |
| Registered ID | openAgent's registry, or another accredited issuer |
| Wallet and main key | openWallet, never on the node |
| Number, history and personal lessons | The worker's factory |
| Skills | The domain's shared library |
| Client and project facts | The project |

Atlas can be active on one node at a time. When a job ends, its sandbox is removed and
the worker's record remains. In the first version, proposed lessons are recorded for review but
not loaded into later jobs.

[All diagrams](README.md) · Next: [One job from request to result](job-lifecycle.md)
