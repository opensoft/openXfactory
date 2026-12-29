# The Memory Gateway

Status: draft
Kind: reference
Repository context: openXfactory

The Memory Gateway decides what each request may see or save. The memory products behind it
only store and find information.

```mermaid
flowchart TB
    accTitle: The Memory Gateway
    accDescr: A management team or worker asks the Memory Gateway for context. The gateway checks identity, consent and purpose before it contacts any store. It then uses short-lived access to read replaceable memory stores and returns a small packet. A proposed lesson needs review before it is shared.
    asker["Management team<br/>or worker"]
    subgraph gateway["Memory Gateway · rules agreed"]
        checks["Checks first<br/>Identity, consent, purpose<br/>rules agreed"]
        adapters["Store adapters<br/>Short-lived access<br/>rules agreed"]
        packet["Context packet<br/>Only what is needed<br/>rules agreed"]
        lessons["Lesson review<br/>Before wider sharing<br/>rules agreed"]
        audit["Audit and usage<br/>Every request<br/>rules agreed"]
    end
    stores["Memory stores<br/>Replaceable products"]
    asker -->|Request| checks
    checks -->|Allowed| adapters
    adapters <--> stores
    adapters --> packet
    packet -->|Bounded context| asker
    asker -.->|Proposed lesson| lessons
    lessons -->|Approved| adapters
    checks --> audit
    class checks,adapters,packet,lessons,audit draft
    class asker,stores out
    click asker href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/management-teams.md" "Open: The management teams"
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style gateway fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **Checks come before any store is contacted.** A refused request never reaches the data.
- **Callers never hold a store's password.** The gateway gets short-lived access itself.
- **A packet is small on purpose.** It holds only what this job needs.
- **A lesson is not a rule.** Private information cannot move to a wider team without review.
- **Stores can be swapped.** GBrain, Honcho, AgentMemory and Postgres are examples.
- **A worker's own scratch memory stays separate.** It does not enter the gateway by itself.

The rules are ratified. This page does not claim that a shared gateway is running. See the
[Memory Gateway architecture](../customer-memory-gateway-architecture.md).

[All diagrams](README.md) · Next: [Access and keys](access-and-keys.md)
