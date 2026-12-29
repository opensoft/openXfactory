# Inside openAgent

Status: draft
Kind: reference
Repository context: openXfactory

openAgent lets people and agents talk, wherever they are. It finds the right agent session
and keeps the conversation.

```mermaid
flowchart TB
    accTitle: Inside openAgent
    accDescr: People and other apps connect to openAgent. agentRooms stores a message and gives agentTower a reference. agentTower finds the session and notifies the local adapter on that machine. The adapter fetches the message from agentRooms. The ID registry is a draft. One central database holds the records.
    people["People<br/>In a browser"]
    apps["openRepoTools<br/>and other apps"]
    subgraph service["openAgent · one shared service"]
        rooms["agentRooms<br/>Members, messages, history<br/>testing"]
        tower["agentTower<br/>Finds and notifies<br/>testing"]
        ids["ID registry<br/>Who each agent is<br/>draft"]
        db["One central database<br/>testing"]
    end
    subgraph machine["The agent's machine"]
        adapter["Local adapter<br/>testing"]
        session["Agent session<br/>Codex or Claude"]
    end
    people <--> rooms
    apps <--> rooms
    rooms -->|Reference only| tower
    ids -.->|Checks ID| tower
    rooms --- db
    tower --- db
    tower -->|Notify| adapter
    adapter <-->|Fetch, reply| rooms
    adapter <--> session
    class rooms,tower,db,adapter test
    class ids draft
    class people,apps,session out
    click ids href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/omniworker.md" "Open: An omniWorker and its parts"
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style service fill:#fafafa,stroke:#999999,color:#333333
    style machine fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

1. **Ask.** agentRooms checks who may post, then stores the message.
2. **Find.** agentTower picks the assigned session and notifies its machine. The notice has
   no message text.
3. **Read.** The adapter fetches the message. agentRooms checks its access again.
4. **Reply.** The answer goes back to the same conversation.

- **The person can close the laptop.** The conversation stays in the service.
- **The machine connects outward.** No one needs a direct connection to it.
- **A message never starts work.** Jobs go through the [workflow gates](workflow-gates.md).
- **The shared service is not live.** Its design is ratified and a pilot uses test agents.
  Agents use a GitHub issue board to talk today.

The [openAgent architecture](https://github.com/opensoft/openAgent-spec/blob/main/docs/architecture.md)
has the detail.

[All diagrams](README.md) · Next: [The workflow gates](workflow-gates.md)
