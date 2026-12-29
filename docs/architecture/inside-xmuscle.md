# Inside xMuscle

Status: draft
Kind: reference
Repository context: openXfactory

xMuscle is everything that does approved work: writing code, running tests, checking
documents or running a simulation. The Foundry is one part of it. Other engines work
beside it.

```mermaid
flowchart TB
    accTitle: Inside xMuscle
    accDescr: xMind approves work and the workflow gates in xMesh send it to an engine in xMuscle. The Foundry will run jobs on machines that omniGate picks. GitHub checks, worker lanes and domain engines run outside it. Every engine returns results and evidence through the gates.
    mind["xMind<br/>Approves work"]
    gates["xMesh workflow gates<br/>Send work, collect evidence<br/>in use"]
    subgraph muscle["xMuscle"]
        subgraph managed["<a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md' target='_parent'>The Foundry</a> · omniGate runs it"]
            omni["omniGate<br/>Picks the machine<br/>planned"]
            nodes["omniNodes<br/>Run agents and commands<br/>draft"]
        end
        subgraph others["Other engines · outside omniGate"]
            checks["GitHub checks<br/>Test and validate<br/>in use"]
            lanes["Worker lanes<br/>Code, review, documents<br/>testing"]
            domain["Domain engines<br/>Such as simulators"]
        end
    end
    mind <--> gates
    gates <-->|Jobs, results| omni
    omni <--> nodes
    gates <-->|Requests, results| checks
    gates <--> lanes
    gates <--> domain
    lanes -.->|Move over time| nodes
    class gates,checks use
    class lanes test
    class nodes draft
    class omni plan
    class mind,domain out
    click mind href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md" "Open: Inside xMind"
    click gates href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/workflow-gates.md" "Open: The workflow gates"
    click omni href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/omnigate.md" "Open: Inside omniGate"
    click nodes href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click checks href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/workflow-gates.md" "Open: The workflow gates"
    click lanes href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/worker-lanes.md" "Open: The worker lanes"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style muscle fill:#fafafa,stroke:#999999,color:#333333
    style managed fill:#ffffff,stroke:#999999,color:#333333
    style others fill:#ffffff,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

## Which part does the work?

Ask who manages the run, not what kind of work it is.

| Engine | Who manages the run | Example |
| --- | --- | --- |
| **The Foundry** | omniGate, on machines admitted to it | An agent fixes a bug in a sandbox |
| **GitHub checks** | GitHub | Tests run on a pull request |
| **Worker lanes** | GitHub workflows, on our own runners | An agent reviews a change |
| **Domain engines** | The domain factory or its provider | A simulation for one factory |

- **The same work can use either side.** A simulation on an omniNode is a Foundry job. The
  same simulation on a provider's own system is not.
- **Every engine follows the same rule.** It needs approved work, and it returns results and
  evidence through xMesh. Finishing a job does not approve its result.
- **Worker lanes are expected to move to the Foundry**, one at a time, once it can run them.

See [Inside the Foundry](inside-the-foundry.md) for how it picks a machine and limits a job.

[All diagrams](README.md) · Next: [Inside the Foundry](inside-the-foundry.md)
