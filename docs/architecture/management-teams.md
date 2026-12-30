# The management teams

Status: draft
Kind: reference
Repository context: openXfactory

xMind has three management teams, called the **Foremen**. Each one speaks for a different
interest, and none can take over another's role.

```mermaid
flowchart TB
    accTitle: The management teams
    accDescr: A request starts with the Subject team, which speaks for one patient, project or customer. The Tenant team checks the client organization's rules. Routine work with standing approval goes straight to the approval service. Other work goes to the Domain team, and high-risk work also goes to a person.
    subject["Subject team<br/>One patient or project<br/>in use"]
    tenant["Tenant team<br/>The client organization<br/>in use"]
    domain["Domain team<br/>Expert rules and policy<br/>in use"]
    person["A person<br/>Reviews high-risk work"]
    approve["Approval service<br/>Records the decision<br/>in use"]
    subject -->|Request and consent| tenant
    tenant -->|Routine, already approved| approve
    tenant -->|Needs expert judgment| domain
    domain -->|Within policy| approve
    domain -->|High risk or unclear| person
    person -->|Decision| approve
    class subject,tenant,domain,approve use
    class person out
    click approve href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef out fill:#ffffff,stroke:#777777,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

| Team | Speaks for | Keeps | Example in a medical factory |
| --- | --- | --- | --- |
| **Subject** | One customer subject | Consent, preferences and private history | A patient |
| **Tenant** | The client organization | Staff, local rules and integrations | A clinic |
| **Domain** | The field of work | Expert policy, quality checks and shared lessons | Medicine |

- **The route depends on the risk.** Routine work can use a standing approval. Work that is
  high risk, regulated or unclear goes to a person.
- **A team may start work, but only within its limits.** It can never weaken another team's
  rule.
- **Private information stays with its team.** Sharing a lesson more widely needs review.
- **Older documents say Hermes** for these layers, such as "Tenant Hermes". Hermes is the
  service that runs them today.

The [domain factory model](../xfactory-domain-factory-model.md#three-hermes-layers) has the
full rules.

[All diagrams](README.md) · Next: [The approval service](approval-service.md)
