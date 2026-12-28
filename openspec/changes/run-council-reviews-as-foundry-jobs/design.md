# Design: council reviews as Foundry jobs

Status: draft

## Context

The [council contract](../../../contracts/council-convening/README.md) defines the
reviewer list, each assignment, key registration and the signed return. It is ratified
but not active. The Foundry is a local draft, and omniGate is not built.

## Goals / Non-Goals

**Goals**

- Change the agent or model behind a reviewer without changing xMind.
- Keep the protections of the council protocol.
- Use the Foundry's normal job path.

**Non-Goals**

- Replacing Hermes as the approval service. That is a separate adapter.
- Changing who reviews, what they review or how a decision is made.
- Moving the step that asks for a review off GitHub.

## Decisions

### 1. One job for each reviewer

```mermaid
sequenceDiagram
    accTitle: One reviewer's job
    accDescr: Hermes issues an assignment. The adapter submits one Foundry job. omniGate places it. openBot registers a new public key, gives the agent the evidence, checks and signs the answer, and returns it through omniGate and the adapter to Hermes.
    participant H as Hermes
    participant A as Reviewer adapter
    participant G as omniGate
    participant B as openBot
    participant R as Agent
    H->>A: Assignment and evidence
    A->>G: One job for this reviewer
    G->>B: Start after permit
    B->>H: Register public key, by way of omniGate
    B->>R: Evidence and question
    R->>B: Opinion
    B->>B: Check format and sign
    B->>G: Signed opinion
    G->>A: Result
    A->>H: Signed opinion, unchanged
    H->>H: Verify and count
```

omniManager sits between omniGate and openBot, as in any Foundry job. The drawing leaves
it out.

**Alternative: one job for the whole council.** It is cheaper, but one fault could affect
every opinion, and the council protocol requires separate jobs.

### 2. openBot signs, not the agent

openBot makes a new key in memory for each job. It registers the public half and destroys
the private half when the job ends. The agent never has access to it. An agent that could
sign could also sign something other than the answer that was checked.

The signature proves which job returned the opinion. It does not prove that the opinion is
right.

### 3. omniGate proves which job it is

The council protocol needs independent proof that a job holds a certain assignment. For a
GitHub job, GitHub gives that proof. For a Foundry job, omniGate does. It links the
assignment to the attempt, node and profile. The assignment names its holder as a
`governed_broker_job`.

Messages between openBot and Hermes pass through omniManager, omniGate and the adapter.
They carry only public keys, proofs and signed opinions. None of the carriers can alter one
without breaking its signature.

### 4. A standing policy approves review jobs

A normal Foundry job needs an approval from Hermes. If a review needed its own review, the
chain would never end. Hermes therefore approves review jobs under a policy the owner has
approved in advance. It covers only the reviewer profile, for an admitted assignment,
within a spending cap. A review job cannot ask for another review.

### 5. Failure stops the review

| What happens | Result |
| --- | --- |
| The job never received its inputs | It may start again while the assignment is valid. |
| The job started, then failed or was lost | This review fails. xMind asks for a new one once, then alerts the owner. |
| The answer has the wrong format | openBot does not sign it, and the review fails. |
| The spending cap is reached | The review fails. |
| The code under review changes | The adapter cancels the open jobs. Late opinions do not count. |
| The chosen agent is unavailable | The job waits or fails. No other agent takes its place. |

### 6. A new engine must qualify first

An **engine** is an exact set of agent, model, settings and openBot release. Each reviewer
has a list of approved engines. A new one is tested on past reviews with known answers,
then runs beside the current one without its opinion counting. The owner then decides.
Removing it from the list stops new jobs that would use it.

### 7. Start on one test machine

Reviews first run on one test machine outside the governed estate, and their opinions do
not count. Governed machines come later, once the
[clearing boundary](../admit-deliberation-clearing-operation/proposal.md) admits Foundry
review jobs. Brett Heap chose this on 2026-12-28.

### 8. No person approves omniGate

Brett Heap chose this on 2026-12-28, so that people are not given routine tasks. Hermes
runs the checks, because omniGate cannot vouch for itself.

| Event | What happens | Person needed? |
| --- | --- | --- |
| Hermes is installed | Its configuration names one omniGate identity. The checks run. | No extra step |
| New omniGate release or scheduled key | The checks run again. | No |
| A check fails | Trust stops and open reviews fail. | No, an alert is sent |
| The fault clears | The checks pass and trust returns. | No, an alert is sent |
| A key may be stolen | Trust stays off until a Hermes update sets a new key. | Yes, for the update |

The council protocol calls identity setup an operator act. The normal Hermes installation
is that act. This change adds no second approval.

**Alternative: the owner approves each installation once.** This is a stronger check on a
wrong configuration, but it adds a task for a person.

### 9. What still needs a person

- Approving the first review policy and any change to its limits.
- Moving a council to the Foundry. Several can be approved together.
- Approving a new engine. A seat's exact model is part of the governed review-authority
  record, so this change does not make model updates automatic.

No review needs a person because of this change. Approvals that policy already keeps for
people do not change.

## Risks / Trade-offs

- **More jobs cost more.** Each review has one cap that covers all of its jobs.
- **Shared blind spots.** Reviewers on the same model can make the same mistake. Each
  council's policy decides whether its reviewers must use different models. Brett Heap
  chose this on 2026-12-28 over one rule for every council.
- **omniGate becomes trusted for identity.** If it were compromised, it could link a job to
  the wrong assignment. Hermes checks every other binding for itself, and people keep the
  approvals that policy reserves for them.
- **A wrong identity in the configuration would be trusted** if that service passed the
  checks. The review of Hermes updates is the only protection, and the alert is the first
  sign.
- **Text in the evidence can try to steer the agent.** It has no tools, keys or network, so
  the harm is limited to a bad opinion.

## Migration Plan

1. Build the adapter against test copies of Hermes and omniGate.
2. Run past reviews on the test machine and compare them with the recorded opinions.
3. Run beside the GitHub path on the same machine. Its opinions are recorded and not counted.
4. Switch one council after the owner approves. Finish or cancel its open reviews first.
5. To go back, stop new reviews, close the open ones and select the GitHub path again.

A review never uses both paths.

## Open Questions

None for the owner. Task 1.3 checks one point with the council protocol owner.
