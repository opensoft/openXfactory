# The sandboxes: safeBot and dangerBot

Status: draft
Kind: reference
Repository context: openXfactory

Each agent job runs its actions in a sandbox, a closed space that is cleared afterwards.
**safeBot** is the normal one. **dangerBot** is for work that needs administrator rights.

```mermaid
flowchart TB
    accTitle: The sandboxes: safeBot and dangerBot
    accDescr: The approved job names its class. openBot's action gate checks each action, then sends it to safeBot for standard work or dangerBot for privileged work. safeBot can use a container. For client data or the open internet it uses a virtual machine. dangerBot uses WSL under its own Windows account or a virtual machine. Neither can reach the machine around it.
    order["Approved job<br/>Names the class"]
    gate["openBot's action gate<br/>Checks every action<br/>testing"]
    subgraph boxes["Sandboxes"]
        safe["safeBot<br/>No administrator rights<br/>testing"]
        danger["dangerBot<br/>Administrator inside only<br/>planned"]
    end
    subgraph levels["Isolation levels"]
        one["Level 1<br/>A container<br/>testing"]
        two["Level 2<br/>WSL, separate account<br/>draft"]
        three["Level 3<br/>A virtual machine<br/>draft"]
    end
    order --> gate
    gate -->|Standard| safe
    gate -.->|Privileged| danger
    safe --> one
    danger -.->|Test data only| two
    danger -.->|Higher risk| three
    class gate,safe,one test
    class two,three draft
    class danger plan
    class order out
    click order href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    click gate href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-a-job.md" "Open: Inside a job"
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    style boxes fill:#fafafa,stroke:#999999,color:#333333
    style levels fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

| Level | Used when |
| --- | --- |
| **1. Container** | The job has no administrator rights, protected data or open internet. |
| **2. WSL** | It needs administrator rights, but uses only test data and approved packages. |
| **3. Virtual machine** | It uses client data or the open internet, or needs administrator rights to run other outside code. |

- **The job's approval picks the sandbox.** An agent cannot move itself from safeBot to
  dangerBot. If it needs more rights, it stops and says why.
- **safeBot moves to level 3** for client data or the open internet.
- **Administrator rights stay inside.** They never apply to the machine itself.
- **A machine must earn a level.** It passes escape tests, and the result lasts 30 days.

Levels 2 and 3 are a draft design, not a tested result.

[All diagrams](README.md) · Next: [An omniWorker and its parts](omniworker.md)
