# The approval service

Status: draft
Kind: reference
Repository context: openXfactory

The approval service applies policy and records each decision. **Hermes** does this today.
It runs no AI model.

```mermaid
flowchart TB
    accTitle: The approval service
    accDescr: xMesh brings a request. The approval service checks it against policy from the management teams. It can collect signed opinions from AI reviewers and a decision from a person. It records the decision and releases an approved job. Anything refused or unanswered does not start.
    request["Request<br/>From xMesh"]
    teams["Management teams<br/>Set the policy<br/>in use"]
    subgraph service["Approval service · Hermes today"]
        policy["Policy check<br/>What does this need?<br/>in use"]
        decide["Decision<br/>Approve or refuse<br/>in use"]
        records["Permanent record<br/>Who, what and why<br/>in use"]
    end
    subgraph help["Asked when policy needs it"]
        reviewers["AI reviewers<br/>Signed opinions only<br/>testing"]
        person["A person<br/>Makes a decision"]
    end
    job["Approved job<br/>Claimed once"]
    stop["Nothing starts"]
    request --> policy
    teams -->|Policy| policy
    policy --> decide
    policy -->|Ask| help
    help -->|Answer| decide
    decide --> records
    records -->|Approved| job
    records -->|Refused| stop
    class teams,policy,decide,records use
    class reviewers test
    class request,person,job,stop out
    click request href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmesh.md" "Open: Inside xMesh"
    click teams href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/management-teams.md" "Open: The management teams"
    click reviewers href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md" "Open: Inside xMind"
    click job href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    classDef use fill:#e3f3e6,stroke:#347345,color:#173b21
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style help fill:#fafafa,stroke:#999999,color:#333333
    style service fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **AI reviewers advise.** The service checks each signature, then applies the policy. An
  opinion alone approves nothing.
- **A decision covers one exact thing.** It names the target, the policy and the reviewer. A
  changed request needs a new decision.
- **No answer means no approval.** If the service is down, nothing starts by default.
- **One job, one claim, one outcome.** Two workers cannot both take the same job.
- **Hermes can be replaced** under a proposal shown in [Inside xMind](inside-xmind.md).

[All diagrams](README.md) · Next: [Inside xMesh](inside-xmesh.md)
