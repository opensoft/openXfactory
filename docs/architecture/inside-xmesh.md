# Inside xMesh

Status: draft
Kind: reference
Repository context: openXfactory

xMesh connects people, agents, xMind and xMuscle. It has three separate paths:
conversation, approved work and memory. Using one gives no rights on another.

```mermaid
flowchart TB
    accTitle: Inside xMesh
    accDescr: People and agents talk through openAgent, which holds agentRooms, agentTower and a draft ID registry. xMind sends approved work through the workflow gates to xMuscle and other systems. The Memory Gateway checks each request for context before it reads a memory store.
    people["People, apps<br/>and agents"]
    mind["xMind<br/>Decides"]
    subgraph mesh["xMesh"]
        subgraph agent["<a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/openagent.md' target='_parent'>openAgent</a> · conversation"]
            rooms["agentRooms<br/>Messages and members<br/>testing"]
            tower["agentTower<br/>Finds the session<br/>testing"]
            ids["ID registry<br/>Who each agent is<br/>draft"]
        end
        gates["Workflow gates<br/>Job rules and evidence<br/>in use"]
        memory["Memory Gateway<br/>Checks, then shares<br/>rules agreed"]
    end
    session["Agent session<br/>On its own machine"]
    muscle["xMuscle, GitHub<br/>and other systems"]
    stores["Memory and<br/>knowledge stores"]
    people <-->|Messages| rooms
    rooms -->|Reference only| tower
    tower -->|Notify| session
    ids -.->|Proves identity| tower
    mind <-->|Approved work| gates
    mind <-->|Context, lessons| memory
    gates <---->|Jobs, results| muscle
    memory <---->|Allowed reads| stores
    class gates use
    class rooms,tower test
    class ids,memory draft
    class people,mind,session,muscle,stores out
    click mind href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md" "Open: Inside xMind"
    click muscle href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmuscle.md" "Open: Inside xMuscle"
    click ids href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/omniworker.md" "Open: An omniWorker and its parts"
    click rooms href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/openagent.md" "Open: Inside openAgent"
    click tower href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/openagent.md" "Open: Inside openAgent"
    click session href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/openagent.md" "Open: Inside openAgent"
    click gates href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/workflow-gates.md" "Open: The workflow gates"
    click memory href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/memory-gateway.md" "Open: The Memory Gateway"
    click stores href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/memory-gateway.md" "Open: The Memory Gateway"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style mesh fill:#fafafa,stroke:#999999,color:#333333
    style agent fill:#ffffff,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

## The three paths

| Path | Question it answers | What it cannot do |
| --- | --- | --- |
| **openAgent** | Who can talk, and which session should hear it? | Start a job |
| **Workflow gates** | Is this work approved, and did it leave the right evidence? | Approve work for xMind |
| **Memory Gateway** | May this request see this information? | Turn a memory into a rule without review |

- **A notification carries no message text.** The agent's session fetches the message from
  agentRooms, which checks its access again.
- **An online session is not a free worker.** omniGate decides where jobs run.
- **IDs are shared.** The proposed registry lets other services check an agent, not only
  openAgent. An ID alone does not give access to anything.
- **Memory stores sit behind the gateway.** Agents never connect to one directly.

The [openAgent architecture](https://github.com/opensoft/openAgent-spec/blob/main/docs/architecture.md)
and the [Memory Gateway architecture](../customer-memory-gateway-architecture.md) have the
detail.

[All diagrams](README.md) · Next: [Inside openAgent](openagent.md)
