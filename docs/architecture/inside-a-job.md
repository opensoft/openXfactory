# Inside a job

Status: draft
Kind: reference
Repository context: openXfactory

The agent asks, openBot decides, and a separate sandbox acts. The agent never holds the model key.

```mermaid
flowchart TB
    accTitle: Inside one agent job
    accDescr: The agent sends each action to openBot's action gate, which records it and passes allowed actions to safeBot or, for privileged jobs, dangerBot. Model calls go through the key broker to the model provider.
    order["Approved work order"]
    subgraph bot["openBot · one job"]
        agent["Agent<br/>Such as Claude Code<br/>testing"]
        gate["Action gate<br/>Checks and records<br/>testing"]
        keys["Key broker<br/>Adds key, limits cost<br/>testing"]
        safe["safeBot<br/>Standard sandbox<br/>testing"]
        danger["dangerBot<br/>Privileged sandbox<br/>planned"]
    end
    model["Model provider"]
    order --> gate
    agent <-->|Action, answer| gate
    agent <-->|Model call| keys
    gate -->|Standard job| safe
    gate -.->|Privileged job| danger
    keys <--> model
    class agent,gate,keys,safe test
    class danger plan
    class order,model out
    click order href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    click keys href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/access-and-keys.md" "Open: Access and keys"
    click safe href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/sandboxes.md" "Open: The sandboxes: safeBot and dangerBot"
    click danger href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/sandboxes.md" "Open: The sandboxes: safeBot and dangerBot"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style bot fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **The job is one kind or the other.** The approved work order says which sandbox it uses. The agent cannot switch.
- **safeBot** starts from the open source code of OpenSandbox. openBot and dangerBot are our own designs.
- **The sandbox matches the risk.** A standard job needs at least isolation level 1, and a
  privileged one needs level 2 or 3. See [isolation levels](inside-the-foundry.md#isolation-levels).
- **Administrator rights stay in the sandbox.** dangerBot does not give the agent rights on the machine.

[All diagrams](README.md) · Next: [The sandboxes: safeBot and dangerBot](sandboxes.md)
