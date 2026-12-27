# Architecture

Status: draft

`openXfactory` defines the open reference stack and common contracts.
The [shared terminology and diagrams](product-naming-and-terminology.md#the-three-parts)
describe three responsibilities within each factory.

- **xFactory Mind (xMind)** manages intent, policy, expertise and approvals.
- **xFactory Mesh (xMesh)** connects participants and governs exchanges.
- **xFactory Muscle (xMuscle)** performs authorized work. Its managed
  distributed execution platform is [the Foundry](product-naming-and-terminology.md#the-foundry).

The top-level `xFactory` repository pins compatible versions of openXfactory,
installation repositories and domain factories. Each domain supplies its own
teams, policies and worker definitions. See [Family and factories](product-naming-and-terminology.md#family-and-factories),
[repository topology](terminology-and-repo-topology.md) and
[Decision 0002](decisions/0002-xfactory-aggregation-repo.md).

Credential access across those domain stacks is governed by the
[xFactory Credential Access Model](credential-access-model.md). Domain repos
declare credential requirements, clients bind those requirements to real secret
providers, Hermes approves runtime use, and Omnigent workers receive only
short-lived scoped grants.

Hermes Mixture of Agents reasoning is governed by
[Hermes Mixture Of Agents For xFactory](hermes-mixture-of-agents-for-xfactory.md).
Mixture of Agents is a Hermes reasoning pattern, not a new execution authority:
reference agents advise, the acting Hermes role synthesizes, Hermes gates
decide, the xFactory layer enforces, and Omnigent workers execute bounded work.

## Roles

<a id="hermes"></a>

<a id="xfactory-foremen"></a>

### xFactory Mind

The [Domain, Tenant and Subject teams](product-naming-and-terminology.md#mind-and-its-leaders)
each have a lead agent called a **Forman**. The three leaders for a
particular subject, tenant and domain are the **Formen**. xMind includes
their teams, specialists and shared services. The [party ladder](party-ladder.md)
explains which people and organizations they serve.

Hermes is the current management provider. The [released layer vocabulary](../contracts/policies/layer-vocabulary.yaml)
names the three roles Domain Hermes, Tenant Hermes and Subject Hermes.

xMind manages the following responsibilities.

- intent approval
- policy authority
- memory and durable governance history
- portfolio or domain governance context
- approval control
- cross-project or cross-domain dashboards
- OpenSpec-managed change state
- review coordination

Hermes may read domain execution artifacts for status and traceability, but Hermes does not run domain agent implementation work directly.

Hermes may use Mixture of Agents presets inside a domain, tenant, or subject
Hermes layer. A mix can improve reasoning quality by collecting independent
reference-agent opinions and synthesizing them through an acting Hermes role.
The mix output is evidence or recommendation only until the owning Hermes gate,
review council, accountable human, or external enforcement system approves the
next transition.

The native Hermes pattern is `panel_synthesis`. xFactory adds `scored_vote` and
`deliberative_council` protocols when the domain needs explicit scoring,
rebuttal rounds, consensus, dissent records, and audit-grade review.

### OpenSpec

OpenSpec is the durable spec-change ledger used by Hermes.

OpenSpec owns:

- current system specifications
- proposed changes
- change proposals
- delta requirements
- design notes
- implementation task intent
- archive history after accepted changes

OpenSpec remains the source of truth for approved requirement change intent.

### xFactory Layer

[xFactory Mesh](product-naming-and-terminology.md#mesh-and-its-contracts)
connects teams, applications, knowledge sources and execution systems.
The xFactory layer defines the composition and workflow contracts that
govern these connections across openXfactory and each DomainxFactory.

It owns:

- required stack-part contracts
- the xMind layer contract for Subject, Tenant, and Domain (legacy
  customer/client/domain; see `contracts/policies/layer-vocabulary.yaml`)
- default responsibilities for each xMind layer
- workflow contracts
- avatar-first UI contracts
- gate definitions
- state transitions
- traceability expectations
- routing contracts
- admission records
- review record requirements
- audit expectations
- handoff boundaries between governance, execution, and enforcement systems

The xFactory layer requires each DomainxFactory to map the xMind Subject,
Tenant, and Domain layers to concrete names and authority scopes. Each domain
factory defines its own terminology, policies, memory boundaries, and agents.

### DomainxFactory Repos

DomainxFactory repos are instantiated domain stacks that consume `openXfactory`
contracts and specialize the xFactory layer for a domain.

Examples:

```text
codeXfactory
  software, code, repository, and engineering workflows
  Omnigent runs coding and engineering agents

medXfactory
  clinical, medical, patient, and diagnostic workflows
  Omnigent runs clinical and medical reasoning agents

opsXfactory
  sysops, devops, IT administration, identity, infrastructure, and tenant operations
  Omnigent runs IT operations agents
```

A domain factory owns:

- domain-specific execution model
- domain-specific DocTypes or artifacts
- domain-specific agent population
- domain-specific validation outputs
- domain-specific review package shape
- domain-specific implementation guidance
- domain-specific avatar personas, controls, safety overlays, and UI runtime
  implementation

### Domain Omnigent Layer

[xFactory Muscle](product-naming-and-terminology.md#muscle-and-its-workers)
covers approved execution, including independently operated engines.
Within the Foundry, omniGate checks eligibility. Omnigent divides approved
work into tasks and assigns them to omniWorkers on eligible omniNodes.
The domain Omnigent layer supplies domain-specific tools and checks.
Results return through xMesh for review.

It may produce:

- proposals
- assessments
- simulations
- implementation artifacts
- review packets
- summaries
- traceability artifacts

It must not own:

- Hermes approval authority
- domain-neutral workflow contracts
- final clinical, business, or governance decisions
- final external enforcement controls

### External Enforcement Systems

External enforcement systems own final enforcement where applicable.

Examples:

```text
GitHub branch protection and merge queue for engineering repositories
clinical chart/order systems for medical workflows
compliance systems for regulated review records
```

The enforcement system depends on the domain.

## Semantic Plane

Meaning and authority have distinct owners. openXfactory defines the
xFactory semantic kernel and the ontology meta-contract
([contracts/domain-ontology/](../contracts/domain-ontology/README.md));
each DomainxFactory's Domain Hermes owns its content-addressed ontology
package and answers for its measurable quality; Tenant Hermes binds local
codes; Subject Hermes instantiates and never publishes. Runtime work
receives bounded, digest-pinned semantic contexts (closed term subsets,
worker-scoped for Omnigent) — never an unrestricted corpus — and no
semantic result can grant authority, consent, approval, or cross-layer
access. Term-by-term ownership and the collision registers live in
[Domain-Ontology Semantic Inventory And Decisions](domain-ontology-semantic-decisions.md);
the lifecycle guide is [Domain-Ontology Guide](domain-ontology-guide.md).

## Authority Model

```text
xMind (Hermes and OpenSpec)
  manages intent, policy, approval, memory, and change history

xMesh (xFactory layer)
  governs contracts, gates, traceability, routing, state transitions, and audit rail

DomainxFactory repo
  owns domain-specific execution interpretation

xMuscle (including the Foundry)
  performs approved work and returns evidence through xMesh

External enforcement system
  owns final enforcement where applicable
```
## Domain Examples

```text
codeXfactory
  xFactory layer + engineering policy + coding agents + repo enforcement

medXfactory
  xFactory layer + medical policy + clinical agents + clinician review

opsXfactory
  xFactory layer + operations policy + IT agents + privileged action review
```

These factories share a workflow structure. Each domain owns its artifacts and agent teams.

## Avatar-First UI

The shared xFactory user experience is avatar-first: an AI avatar is the main
interaction surface for guided conversation, intake, review, explanation, and
handoff. Conventional UI remains available for controls, context, transcript,
settings, evidence, and workflow state.

openXfactory owns the domain-neutral avatar-first UI contract. Domain factory
repos specialize it with domain personas, language, safety policy, handoff
roles, tool boundaries, and implementation details.

See [Avatar-First UI Standard](avatar-first-ui-standard.md).
