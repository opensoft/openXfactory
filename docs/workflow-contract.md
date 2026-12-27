# Workflow Contract

Status: draft

The [shared terminology](product-naming-and-terminology.md#the-three-parts)
describes the participants in this workflow. xMind manages intent and
review. xMesh governs each handoff. xMuscle executes approved work and
returns evidence. Each domain defines its own execution rules.

## Required Workflow

1. Approved intent exists in a durable governance/specification record.
2. Hermes approves the intent for decomposition.
3. The appropriate domain factory accepts the approved scope.
4. The domain factory decomposes the scope into bounded, traceable, reviewable work units.
5. The xFactory gates in xMesh determine which work units are admitted for execution.
6. Domain Omnigent coordinates bounded execution. For [Foundry assignments](product-naming-and-terminology.md#the-foundry), omniGate checks eligibility and Omnigent assigns each task to an eligible omniWorker on an omniNode.
7. Deterministic checks or domain-specific validation run where applicable.
8. Domain review runs before any external enforcement or clinical/business action.
9. Hermes or the configured governance layer approves admission to the next state.
10. The external enforcement system enforces final state where applicable.
11. Evidence, review records, and traceability artifacts are archived.

## Handoff Rule

OpenSpec or another Hermes-approved intent record is used before domain execution.

```text
xMind approves intent through Hermes
  -> xMesh supplies contract and gate context
  -> domain factory accepts the work
  -> domain factory decomposes into bounded work units
  -> xMuscle performs approved work under domain Omnigent coordination
  -> deterministic/domain validation runs
  -> xMesh returns evidence for domain review
  -> xMind evaluates admission to the next state
  -> external enforcement system enforces final state where applicable
```

## Domain Specialization

The domain factory decides the agent population and domain artifacts.

```text
codeXfactory
  uses Omnigent to run coding and engineering agents
  produces code changes, tests, branch reviews, PR admission packets, and merge readiness evidence

medXfactory
  uses Omnigent to run clinical and medical reasoning agents
  produces patient-modeling artifacts, diagnostic hypotheses, simulations, reliability assessments, specialist reviews, and clinician review packages
```

The factories follow the same workflow with distinct domain agents and artifacts.

## Avatar-First UI Rule

Avatar-first UI is the standard user-facing interaction model for xFactories,
but it does not change workflow authority.

```text
avatar UI
  -> presents conversation, controls, context, transcript, and handoff

xMesh workflow gates
  -> decide workflow admission and state transitions

Hermes and accountable domain roles
  -> own policy, approval, review, and authority decisions
```

The avatar may request tools and render approved results. It must not bypass
approved intent, credential grants, review gates, or external enforcement
requirements.

## Non-Negotiable Gates

- No domain execution starts without approved intent.
- No domain execution starts outside the applicable domain factory boundary.
- No domain agent output becomes authoritative without the required workflow gates.
- No high-risk action proceeds without deterministic gate evaluation where required.
- No external enforcement occurs without a review/admission record.
- No domain-specific runtime data, secrets, credentials, production memory stores, or generated workspaces belong in `openXfactory`.
- No clinical, engineering, or business final action is owned by openXfactory itself.

## Initial Admission States

```text
proposed
approved-for-decomposition
decomposed
approved-for-execution
execution-ready
execution-complete
validation-passed
review-passed
approved-for-external-enforcement
enforcement-running
enforcement-blocked
enforcement-complete
archived
```

## Engineering Implementation Pointer

Engineering-specific implementation details live in `codeXfactory/codeXfactory`.

That repo defines coding agents, engineering decomposition, Spec Kit engineering flow, branch review, PR admission, and merge readiness.

## Medical Implementation Pointer

Medical-specific implementation details live in `MedxSoft/medXfactory`.

That repo defines clinical agents, patient truth modeling, diagnostic Dream-RAG, Root Truth DBs, simulation, foundational data reliability, specialist pods, and clinician review packages.
