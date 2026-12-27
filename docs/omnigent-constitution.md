# Domain Omnigent Execution Boundary

Status: draft

`openXfactory` defines the [shared execution vocabulary](product-naming-and-terminology.md#muscle-and-its-workers).
Domain factories own their respective execution rules.

## Neutral Rule

Domain Omnigent coordinates bounded xMuscle work under Hermes policy and
xMesh workflow gates. In [the Foundry](product-naming-and-terminology.md#the-foundry),
omniGate checks eligibility and Omnigent assigns approved tasks to
omniWorkers on enrolled omniNodes. The worker returns evidence for review.
The accountable person and external system retain final authority.

```text
xMind (Hermes)
  manages intent, policy, approval, memory, and governance history.

xMesh (xFactory layer)
  governs contracts, gates, traceability, routing, state transitions,
  memory/knowledge provider bindings, and audit.

xMuscle
  performs approved domain work, including managed Foundry assignments.
```

## Memory And Expert Knowledge

Domain Omnigent workers do not attach directly to authoritative expert memory,
root-truth DBs, vector indexes, graph stores, source workspaces, case-pattern
stores, playbooks, or evaluation memory for governed work.

They request bounded expert context through `xfactory.memory.context_packet`.
The xFactory Memory Gateway verifies caller identity, expert profile, workflow
purpose, provider binding, source-authority policy, allowed knowledge scope,
usage/audit policy, and migration route before provider I/O. Direct provider
access is limited to read-only, operator-scoped, non-production or shadow
diagnostics and can never create authoritative expert context.

## Domain Implementations

Engineering-specific Omnigent rules now live in:

- `codeXfactory/codeXfactory/docs/engineering-omnigent-constitution.md`
- `codeXfactory/codeXfactory/docs/omnigent-coding-agent-workflow.md`

Medical-specific Omnigent rules live in:

- `MedxSoft/medXfactory`

## Boundary

```text
codeXfactory
  uses Omnigent to run coding and engineering agents.

medXfactory
  uses Omnigent to run clinical and medical reasoning agents.
```

The [worker archetypes](product-naming-and-terminology.md#worker-roles) describe the tasks these agents perform. Their domain names carry no additional authority.
