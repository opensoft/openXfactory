# Inside the Foundry

Status: draft
Kind: reference
Repository context: openXfactory

omniGate decides where a job runs. The machine's own omniManager must then collect a one-time permit before it receives any input.

```mermaid
flowchart TB
    accTitle: Inside the Foundry
    accDescr: An approved job names one ring. omniGate checks the ring and the risk, reserves capacity and sends a launch request through a replaceable launcher. omniManager on the chosen omniNode redeems the permit and starts openBot or a fixed command. The Enrollment Broker supplies leases.
    job["Approved job<br/>Names one ring"]
    subgraph foundry["The Foundry"]
        gate["omniGate<br/>Checks ring and risk<br/>Picks the node<br/>planned"]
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
    click job href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    click gate href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/omnigate.md" "Open: Inside omniGate"
    click launcher href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    click manager href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    click bot href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-a-job.md" "Open: Inside a job"
    click broker href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/access-and-keys.md" "Open: Access and keys"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style foundry fill:#fafafa,stroke:#999999,color:#333333
    style node fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **omniGate chooses the node.** The launcher only delivers the request, so it can be replaced without changing where work goes.
- **Every job belongs to one ring.** A ring is an approved source of work with its own
  members, terms and data limits. A node takes work only from rings its owner has joined and
  selected. A factory that uses only its own machines has one private ring.
- **Risk sets the isolation.** The table below shows the three levels. omniGate uses only
  nodes tested for the level a job needs.
- **The permit works once.** If approval is withdrawn before the node redeems it, nothing starts.
- **Some machines need another check.** A governed host must also pass the clearing boundary.
- **Privileged repair of a node is separate.** It needs its own approval and an emptied node.

## Isolation levels

These levels are a draft. Fixed rules set the level from the job's rights, code, data,
network access and credentials. If no rule fits, the Domain, Tenant and Subject management
teams each choose a level, and the highest one applies.

| Level | The job runs in |
| --- | --- |
| 1 | A container |
| 2 | WSL under its own Windows account |
| 3 | A virtual machine that is deleted afterwards |

[All diagrams](README.md) · Next: [Inside omniGate](omnigate.md)
