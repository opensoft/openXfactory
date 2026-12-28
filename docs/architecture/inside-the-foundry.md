# Inside the Foundry

Status: draft
Kind: reference
Repository context: openXfactory

omniGate decides where a job runs. The machine's own omniManager must then collect a one-time permit before it receives any input.

```mermaid
flowchart TB
    accTitle: Inside the Foundry
    accDescr: An approved job reaches omniGate, which reserves capacity and sends a launch request through a replaceable launcher. omniManager on the chosen omniNode redeems the permit and starts openBot or a fixed command. The Enrollment Broker supplies leases.
    job["Approved job<br/>from xMesh"]
    subgraph foundry["The Foundry"]
        gate["omniGate<br/>Place and permit<br/>planned"]
        launcher["Launcher<br/>Replaceable<br/>draft"]
        subgraph node["omniNode · one of many"]
            manager["omniManager<br/>Checks before start<br/>planned"]
            bot["openBot<br/>Agent jobs<br/>testing"]
            command["Fixed command<br/>No agent<br/>draft"]
        end
    end
    broker["Enrollment Broker<br/>Leases<br/>built, not live"]
    job --> gate
    gate -->|Launch request| launcher
    launcher --> manager
    manager <-->|Permit, results| gate
    broker -->|Lease| manager
    broker -.->|Lease check| gate
    manager --> bot
    manager --> command
    class gate,manager plan
    class launcher,command draft
    class bot,broker test
    class job out
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style foundry fill:#fafafa,stroke:#999999,color:#333333
    style node fill:#fafafa,stroke:#999999,color:#333333
```

[What the colors mean](README.md#status-labels)

- **omniGate chooses the node.** The launcher only delivers the request, so it can be replaced without changing where work goes.
- **The permit works once.** If approval is withdrawn before the node redeems it, nothing starts.
- **Some machines need another check.** A governed host must also pass the clearing boundary.
- **Privileged repair of a node is separate.** It needs its own approval and an emptied node.

[All diagrams](README.md) · Next: [Inside a job](inside-a-job.md)
