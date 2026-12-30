# Inside omniGate

Status: draft
Kind: reference
Repository context: openXfactory

omniGate decides which worker and machine run an approved job. It never approves work
itself.

```mermaid
flowchart TB
    accTitle: Inside omniGate
    accDescr: xMind sends an approved job. omniGate checks its ring, worker and risk level, reserves a machine and issues a one-time permit. A launcher takes only a reference to the machine. When omniManager redeems the permit, omniGate checks everything again before it releases the inputs. Results and evidence return to omniGate, which reports to xMind.
    job["Approved job<br/>From xMind"]
    facts["Current facts<br/>Lease, worker, ring, tests"]
    fit["omniGate checks the fit<br/>Ring, skills, risk<br/>planned"]
    reserve["omniGate reserves a machine<br/>Issues a one-time permit<br/>planned"]
    launcher["Launcher<br/>Carries a reference only<br/>draft"]
    manager["omniManager on the omniNode<br/>Redeems the permit<br/>planned"]
    again["omniGate checks again<br/>Then releases inputs<br/>planned"]
    run["omniNode runs the job<br/>Returns evidence<br/>planned"]
    verify["omniGate verifies the result<br/>Right job and machine<br/>planned"]
    outcome["xMind<br/>Records the outcome"]
    job --> fit
    facts --> fit
    fit --> reserve
    reserve --> launcher
    launcher --> manager
    manager --> again
    facts -->|Checked again| again
    again -->|Work order, inputs| run
    run --> verify
    verify --> outcome
    class launcher draft
    class fit,reserve,again,verify,manager,run plan
    class job,facts,outcome out
    click job href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/job-lifecycle.md" "Open: One job from request to result"
    click run href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-a-job.md" "Open: Inside a job"
    click launcher href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click manager href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click outcome href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/approval-service.md" "Open: The approval service"
    click facts href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/access-and-keys.md" "Open: Access and keys"
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

- **It checks twice.** Approval can be withdrawn between placing a job and starting it.
- **A permit works once.** It names one job, one worker and one machine.
- **The highest risk sets the isolation.** If no rule fits, the
  [management teams](management-teams.md) decide, and the job waits.
- **It never moves a job to an easier place.** If no suitable machine is free, the job waits.
- **An unclear ending is held.** omniGate does not retry work that may still be running.

This is a draft design. Nothing is built yet.

[All diagrams](README.md) · Next: [One job from request to result](job-lifecycle.md)
