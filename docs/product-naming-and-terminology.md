# Product naming and terminology

Status: draft
Kind: reference
Repository context: openXfactory
Proposed by: [centralize-product-naming](../openspec/changes/centralize-product-naming/proposal.md)

Use this page as the **single source of truth for shared xFactory terminology**.
Link to a section when writing a guide, a diagram or a product description.
Technical contracts govern behavior, permissions and machine identifiers.

[Overview](#the-three-parts) · [Formen](#mind-and-its-leaders) ·
[Connections](#mesh-and-its-contracts) · [Foundry](#the-foundry) ·
[Worker roles](#worker-roles) · [Historical names](#compatibility-and-historical-spellings)

## The three parts

**xMind** decides what to pursue. **xMesh** connects the participants and
governs how work moves. **xMuscle** performs that work. **The Foundry** is
the distributed execution platform within xMuscle.

| Architectural name | Short form | Responsibility | Current terminology |
| --- | --- | --- | --- |
| **xFactory Mind** | **xMind** | Management, expertise, policy, memory and approvals | Hermes powers the three management teams. |
| **xFactory Mesh** | **xMesh** | Contracts, connections, routing, workflow gates, traceability and audit | The xFactory layer defines the shared rules. **Interlock** remains a proposed name. |
| **xFactory Muscle** | **xMuscle** | Execution, computation, generation, testing and verification | **The Foundry** provides managed capacity. Other approved engines can also perform work. |

```mermaid
flowchart TB
    accTitle: The three parts of xFactory
    accDescr: xMind sends approved intent through xMesh and receives evidence. xMuscle includes the Foundry and other approved execution engines.
    mind["xMind<br/>Management"]
    mesh["xMesh<br/>Coordination"]
    subgraph muscle["xMuscle · Execution"]
        foundry["The Foundry<br/>Managed workers"]
        engine["Independent engines<br/>Approved services"]
    end
    mind -->|Approved intent| mesh
    mesh -->|Evidence for review| mind
    mesh <-->|Jobs and results| foundry
    mesh <-->|Requests and replies| engine
    style muscle fill:#fffaf1,stroke:#a46621,color:#60370b
    classDef management fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef coordination fill:#e0f5f3,stroke:#247770,color:#104a45
    classDef platform fill:#fff0da,stroke:#a46621,color:#60370b
    class mind management
    class mesh coordination
    class foundry,engine platform
```

Use the full architectural names on first mention and the short forms after
that. They describe responsibilities. A provider can change without changing
the name of the responsibility. The diagrams illustrate relationships and
example assignments. They make no claim about live capacity or access.

## Family and factories

| Established term | Meaning |
| --- | --- |
| **xFactory** | The product family. The [assembly repository](https://github.com/opensoft/xFactory/blob/507e4e46aab542fab019f32c93fa1054dc60e5a4/README.md#terms) pins compatible versions of the reference stack, installers and domain factories. |
| **openXfactory** | The open reference stack. It defines the common architecture, vocabulary, contracts and conformance rules for all three parts. |
| **xFactory layer** | The shared composition and workflow rules inside openXfactory and each domain factory. They specify which parts fit together and how work passes between them. |
| **DomainxFactory** | A placeholder for a factory that specializes the shared stack. Each domain owns its team roster, policies, business rules, worker profiles and tools. |

Each factory specializes all three parts. Several factories can use the
same Foundry while reserving capacity for private work. Sharing infrastructure
confers no access to another factory's jobs, data or credentials.

```mermaid
flowchart TB
    accTitle: How domain factories share the Foundry
    accDescr: Three domain factories consume openXfactory contracts. Each sends separately authorized work to isolated Foundry workspaces.
    ref["openXfactory<br/>Shared contracts"]
    ref --> code["codeXfactory<br/>Engineering<br/>Repositories<br/>Coding and tests"]
    ref --> med["medXfactory<br/>Medical teams<br/>Knowledge<br/>Simulations"]
    ref --> ops["opsXfactory<br/>Operations<br/>Infrastructure<br/>Diagnostics"]
    code -->|Eligible work| platform
    med -->|Eligible work| platform
    ops -->|Eligible work| platform
    platform["The Foundry<br/>Isolated jobs"]
    style ref fill:#e0f5f3,stroke:#247770,color:#104a45
    style platform fill:#fff0da,stroke:#a46621,color:#60370b
```

Preserve the spelling of [registered repository names](https://github.com/opensoft/xFactory/blob/507e4e46aab542fab019f32c93fa1054dc60e5a4/.gitmodules).
See [repository topology](terminology-and-repo-topology.md) for ownership
and the [domain factory model](xfactory-domain-factory-model.md#layer-model)
for how the parts fit together.

## Mind and its leaders

**Forman** is the title of one team's lead agent. **Formen** means the
three leaders involved in one subject's work for a given tenant and domain.
**xMind** includes all three teams, their specialists, policy, memory,
approval history and shared management services.

| Management layer | Current provider name | Leader | What the team manages |
| --- | --- | --- | --- |
| **Domain Mind** | Domain Hermes | Domain Forman | Reusable expertise, methods, standards, review quality and escalation |
| **Tenant Mind** | Tenant Hermes | Tenant Forman | The operating organization's policies, staff, resources, security and integrations |
| **Subject Mind** | Subject Hermes | Subject Forman | The particular project, patient or managed system, its context, preferences and permissions |

**Hermes** is the current management provider. Domain, Tenant and Subject
are the shared layer names. The [layer vocabulary](../contracts/policies/layer-vocabulary.yaml)
defines provider labels, domain aliases and released keys. The following
examples show what each team looks after.

| Factory | Domain | Tenant | Subject |
| --- | --- | --- | --- |
| codeXfactory | Software engineering | Engineering organization | Project |
| medXfactory | Medical expertise | Care organization | Patient |
| opsXfactory | IT operations | Operator organization | Managed system |
| ledgerXfactory | Accounting | Firm | Engagement |
| adXfactory | Advertising | Marketing organization | Advertiser |

For one engineering project, the [codeXfactory roster](https://github.com/codeXfactory/codeXfactory/blob/d59bc7e84011a93eb27ddbcc1a8093c382af0884/packages/qa-framework/foremen.mjs#L16-L52)
names the Project Manager (PM) as Subject Forman, the Company Policy Lead
(CPL) as Tenant Forman and the Lead Engineer (LE) as Domain Forman.
“Ask the Tenant Forman” addresses one leader. “Consult the Formen” brings
all three together. A second project can have its own Subject Forman while
sharing the tenant and domain. The [authority model](roles-and-authority.md)
determines what each role may approve.

## Mesh and its contracts

**xMesh** connects management teams, workers, people, applications and
information sources. A connection leaves the connected system's authority
and ownership with that system. For example, GitHub still enforces its
repository rules when xMesh carries a request for review.

```mermaid
flowchart TB
    accTitle: Connections through xMesh
    accDescr: Teams, communications, applications, knowledge sources, external systems and execution engines exchange information through xMesh.
    teams["xMind<br/>Formen and teams"] <--> mesh
    comm["Communication<br/>AgentTower<br/>agentRooms"] <--> mesh
    apps["Applications<br/>openAvatar<br/>openDox"] <--> mesh
    mesh["xMesh<br/>Routing and rules"]
    mesh <--> knowledge["Memory<br/>Knowledge<br/>Ontologies"]
    mesh <--> execution["xMuscle<br/>The Foundry<br/>Other engines"]
    mesh <--> external["GitHub<br/>Azure<br/>Business Central"]
    style teams fill:#e7efff,stroke:#4767ad,color:#142c5c
    style execution fill:#fff0da,stroke:#a46621,color:#60370b
    style mesh fill:#e0f5f3,stroke:#247770,color:#104a45
```

| Function | Vocabulary and responsibility |
| --- | --- |
| Contracts and routing | A **job envelope** describes scope, inputs and expected results. **Workflow gates** determine which transitions and handoffs are allowed. |
| Communication and integration | Messages, APIs, events and connectors carry requests and replies. Receiving a message grants no execution authority. |
| Identity and access | Identity and enrollment contracts bind participants. A **credential broker** provides scoped access without exposing raw credentials to workers. |
| Memory and meaning | The **xFactory Memory Gateway** governs access to context and expert knowledge. Ontologies and domain mappings define how participants interpret terms. |
| Evidence and accountability | Receipts, source references, decisions and audit events connect an assignment to its result and review. |
| Resources | Eligibility and capacity contracts describe permitted work sources, available resources, isolation and limits. The Foundry applies them when placing work. |

See the [workflow contract](workflow-contract.md), [memory contracts](../contracts/memory-gateway/README.md),
[domain ontology](../contracts/domain-ontology/README.md) and
[credential access model](credential-access-model.md).

## Muscle and its workers

**xMuscle** covers the work a factory performs, from generating a patch
to testing a scenario. Classify a component by its responsibility. A
worker that reasons about hypotheses belongs to xMuscle. A management
agent that decides which investigation to authorize belongs to xMind.

### The Foundry

**The Foundry** is the distributed execution platform within xMuscle.
It admits authorized work, identifies eligible resources, coordinates
execution and returns results and evidence through xMesh.

To classify a job, ask two questions. **What work does it do?** That
identifies its xMuscle capability. **Who manages this execution?** A
simulation on a Foundry-managed worker is a Foundry workload. A simulation
run by an independently managed engine via an approved connector also
uses xMuscle. The engine joins the Foundry only when admitted and managed
as Foundry capacity.

```mermaid
flowchart TB
    accTitle: An assignment in the Foundry
    accDescr: omniGate checks eligibility. Omnigent assigns tasks to omniWorkers on eligible omniNodes. Results return through xMesh. The hosts shown are illustrative.
    mesh["xMesh"]
    mesh -->|Approved job| gate["omniGate<br/>Check eligibility"]
    gate -->|Admitted work| orch["Omnigent<br/>Assign tasks"]
    orch --> a["EAGLE<br/>Coding worker"]
    orch --> b["Omni001<br/>Testing worker"]
    orch --> c["STARLING<br/>Simulator"]
    a --> result["Results and evidence"]
    b --> result
    c --> result
    result -->|Return for review| mesh
    style mesh fill:#e0f5f3,stroke:#247770,color:#104a45
    classDef worker fill:#fffaf1,stroke:#a46621,color:#60370b
    class a,b,c worker
    style gate fill:#fff0da,stroke:#a46621,color:#60370b
    style orch fill:#fff0da,stroke:#a46621,color:#60370b
```

Each branch pairs an example **omniNode** with an **omniWorker**. The
machine names illustrate placement choices. Every assignment needs its own
eligibility check. Enrollment alone cannot authorize a job.

| Term | Meaning and usage |
| --- | --- |
| **omniGate** | The gateway into the Foundry. It checks which work may run on which resources. |
| **Omnigent** | The current orchestrator. It divides approved work into tasks, selects eligible workers, coordinates checks and assembles results. Base Omnigent supplies the shared runtime. Domain Omnigent adds domain-specific choices. |
| **omniNode** / **omniNodes** | An enrolled computer or compute host that contributes authorized resources. A host can support several workers subject to its limits. |
| **omniWorker Host Manager** | The local Worker Host App. It manages the worker environment, enrollment, health, renewal and maintenance. |
| **omniWorker** / **omniWorkers** | In an assignment, an individual execution agent or worker on an omniNode. In installation and release records, **omniWorker** remains the name of the worker-host product. Use **omniWorker Host Manager** when describing the manager specifically. |
| **Worker profile** | A definition of a worker's capabilities, tools, permissions, limits and required outputs. |
| **Worker pool** | A set of eligible workers with compatible capabilities. Membership alone confers no assignment. |
| **Execution environment** | The runtime in which a worker operates, such as Windows, Linux, WSL, a container or a VM. |
| **Runner** | A job execution mechanism, such as a GitHub Actions runner. Its registration count does not establish capacity, permission or readiness. |
| **Enrollment Broker** | Issues, renews and revokes worker leases under the enrollment policy. |
| **OmniGate Connect** | The enrollment application through which people configure their device's participation. |
| **OmniGate Rings** | Private or community sources of permitted work. Device choices, data limits and resource budgets further constrain each assignment. |

For example, a browser test specifies the required browser, allowed inputs
and expected evidence. The application owns the test. An eligible
omniWorker can execute it on a suitable omniNode using an isolated workspace.
Another application needs its own authorization and context.

See [worker enrollment](../contracts/worker-enrollment/README.md),
[worker-host product naming](omniworker-naming.md), [Omnigent contracts](../contracts/omnigent/README.md),
[Rings](../openspec/changes/add-omnigate-rings/proposal.md) and
[Connect](https://github.com/opensoft/xFactory/blob/507e4e46aab542fab019f32c93fa1054dc60e5a4/openspec/changes/integrate-omnigate-connect/proposal.md).

### Worker roles

The [worker contract](../openspec/specs/omnigent-domain-overlay/spec.md#requirement-neutral-worker-archetype-vocabulary)
maps each declared worker class to exactly one of five archetypes.
A **Dreamer** generates candidate explanations or solutions. A
**Simulator** tests candidates against a model and its constraints.
Both describe xMuscle roles. Either can run as a Foundry workload when
its profile, inputs and execution environment qualify.

```mermaid
flowchart LR
    accTitle: An example of the five worker roles
    accDescr: A Dreamer generates hypotheses and a Simulator verifies them. A skeptic challenges the results before another worker assembles evidence for review.
    frame["Frame<br/>Question"] --> generate["Generate<br/>Dreamer"]
    generate --> verify["Verify<br/>Simulator"]
    verify --> challenge["Challenge<br/>Skeptic"]
    challenge --> assemble["Assemble<br/>Evidence"]
    classDef worker fill:#fffaf1,stroke:#a46621,color:#60370b
    class frame,challenge,assemble worker
    style generate fill:#fff0da,stroke:#a46621,color:#60370b
    style verify fill:#fff0da,stroke:#a46621,color:#60370b
```

This example begins with an approved assignment. After assembly, xMesh
returns the evidence to xMind for review. A domain may repeat, parallelize
or omit stages as its approved workflow allows.

| Archetype | Responsibility | codeXfactory example | medXfactory example |
| --- | --- | --- | --- |
| `frame` | Structure the problem and constraints | Specification planner | Case framing agent |
| `generate` | Produce candidates | Coding agent | Dreamer (`dream_hypothesis_agent`) |
| `verify` | Exercise candidates against evidence or tests | Test agent | Simulator (`simulation_agent`) |
| `challenge` | Expose weaknesses and alternatives | Branch reviewer | Skeptic agent |
| `assemble_for_admission` | Prepare outputs and evidence for review | Merge readiness agent | Review packet agent |

A [Dreamer or Simulator](https://github.com/MedxSoft/medXfactory/blob/5e5800fe2c111096a7911c6d306e0f79a0b25901/omnigent/domain-overlay.yaml#L71-L141)
is a worker. A Dream object or simulation scenario is a
[governed derived model](governed-derived-model.md). A Dream database
stores derived material. A Root Truth database holds governed source
records. xMesh controls access, and xMind governs review. A hypothesis
or scenario result stays non-authoritative. Workers may prepare evidence
but cannot perform the final merge, sign an order or change a truth record.
The [responsible authority](roles-and-authority.md#authority-layers)
and the relevant external system retain those decisions and actions.

## Supporting products

| Established name | Purpose |
| --- | --- |
| **openAvatar** | Shared avatar client foundation for domain experiences |
| **openXwallet** | Shared wallet standard, validator and conformance examples |
| **openDox** | Standalone document and ideation workbench |
| **openXdox** | Domain mapping that connects openDox to xFactory |

See the [assembly](https://github.com/opensoft/xFactory/blob/507e4e46aab542fab019f32c93fa1054dc60e5a4/README.md#terms),
[avatar decision](domain-neutralization-candidate-register.md#dtn-022-avatar-client-lab-neutral-home)
and [openXdox naming record](openxdox-naming.md) for origin and ownership.

## Compatibility and historical spellings

| When you encounter | How to read it |
| --- | --- |
| Foundry in the original management naming suggestion | The [2026-12-26 naming decision](../openspec/changes/centralize-product-naming/proposal.md#naming-decision) places **the Foundry** under **xMuscle**. Use **xMind** for management. |
| Interlock | Proposed only for xMesh. Use **xMesh** or **the xFactory layer** as appropriate until an independent decision adopts a product name. |
| `xFactory Foremen` or `Formen` in older stack descriptions | The full management stack. Use **xFactory Mind** for this sense in new prose. Preserve historical titles and compatibility fields. |
| `openxFactory`, `codexFactory` or `MedxFactory` | Earlier spellings in records and released identifiers. Use the registered repository names in current prose. |
| `customer` or `client` in legacy layer keys | Interpret through the published mapping as Subject or Tenant respectively. Keep the original keys intact. |
| `Omnigate` or `OmniGate` in existing titles | Preserve the title, including **OmniGate Rings** and **OmniGate Connect**. Use **omniGate** for the gateway. |
| `OmniWorker-Install`, `omniworker`, `Omnigent-Install` | The host installer repository, a machine key and the orchestrator installer repository respectively. Preserve each literal. |

## Changing a name

Record shared naming decisions through OpenSpec. Update the definition
and every affected diagram on this page together. Give the spelling, scope,
status, aliases, previous term, decision date, rationale and evidence.
Retain a lookup entry for superseded usage. Keep proposed names clearly
identified until the owner decides them. Other guides should link to these
definitions instead of maintaining parallel glossaries.

The owner selected the Foundry's placement. The [documentation change](../openspec/changes/centralize-product-naming/proposal.md)
remains in review. Preserve ratified technical records and resolve any
conflict with the owning authority before changing a contract.
