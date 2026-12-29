# One job from request to result

Status: draft
Kind: reference
Repository context: openXfactory

Follow one agent job from top to bottom. This is the proposed flow. Only the steps inside openBot have been tested.

```mermaid
sequenceDiagram
    accTitle: One job from request to result
    accDescr: xMind approves and claims the job. omniGate reserves a node and issues a permit. omniManager redeems it before receiving input, then openBot runs the work. Results return through omniGate and xMind records one outcome.
    participant H as xMind
    participant G as omniGate
    participant L as Launcher
    participant M as omniManager
    participant B as openBot
    H->>G: Approved job
    G->>G: Check ring, worker and risk, reserve node
    G->>L: Launch request, no inputs
    L->>M: Deliver to that node
    M->>G: Redeem one-time permit
    G->>G: Recheck approval
    alt Still allowed
        G->>M: Work order and inputs
        M->>B: Start the job
        B->>B: Check every action
        B->>M: Result and record
        M->>G: Evidence
        G->>H: Result
        H->>H: Record one outcome
    else Withdrawn or expired
        G->>M: Refused, nothing starts
    end
```

Open a part: [xMind](inside-xmind.md) · [omniGate](omnigate.md) ·
[launcher and omniManager](inside-the-foundry.md) · [openBot](inside-a-job.md)

- **xMind makes the decisions.** Hermes is the engine it runs on today.
- **Inputs come last.** The machine receives them only after the second approval check.
- **Uncertain work is held.** If nobody can prove how an attempt ended, it isn't retried automatically.
- **Using the result is a separate decision.** The domain factory makes it after the outcome is recorded.

[All diagrams](README.md) · Next: [Inside a job](inside-a-job.md)
