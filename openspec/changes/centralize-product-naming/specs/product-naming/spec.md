## Purpose

Give writers, implementers and domain teams one reference for xFactory
terminology, including the diagrams that show how the parts work together.

## ADDED Requirements

### Requirement: One authoritative reference for shared names

openXfactory SHALL maintain `docs/product-naming-and-terminology.md` as the
single source of truth for shared human-readable names, meanings, status,
spelling, aliases, naming decisions and architecture diagrams. Current
guides SHALL link to the applicable section. A naming change SHALL update
the definition and affected diagrams together, identify the date, rationale
and decision evidence, and retain historical spellings for lookup.

#### Scenario: Find a term from the repository entrance
- **WHEN** a reader follows the naming link in the README
- **THEN** the reader finds the product family, reference stack, domain factories, shared architecture and supporting products in one reference
- **AND** the reference links to the relevant technical contracts and decision records

#### Scenario: A guide or diagram conflicts with the reference
- **WHEN** a new guide or revised diagram assigns a different spelling, meaning or architectural placement to a shared name
- **THEN** review requires correction or an explicit naming decision before publication
- **AND** historical quotations, pinned records and released identifiers keep their original spelling

### Requirement: Distinguish the three parts and the Foundry

The reference SHALL identify xFactory Mind (xMind), xFactory Mesh (xMesh)
and xFactory Muscle (xMuscle) as architectural names. It SHALL place the
Foundry inside xMuscle as the managed distributed execution platform.
Interlock SHALL remain a proposal for xMesh until separately decided.
Document approval or archival MUST NOT promote a pending product name.

#### Scenario: Explain the architecture
- **WHEN** a reader follows the overview and domain diagrams
- **THEN** xMind manages intent and decisions, xMesh connects participants and governs exchanges, and xMuscle executes work
- **AND** the Foundry is one platform within xMuscle, with other approved execution providers possible
- **AND** the diagrams preserve independent authorization across domains and distinguish the responsibility from its current provider

#### Scenario: Interpret an earlier naming proposal
- **WHEN** a reader looks up the original management naming suggestion
- **THEN** the historical entry points to the superseding Foundry decision and xMind remains the management name
- **AND** a reader can distinguish the selected platform name from the proposed Interlock name and the document review status

### Requirement: Team leaders and the whole management stack are distinct

The reference SHALL map Domain Mind, Tenant Mind and Subject Mind to
Domain Hermes, Tenant Hermes and Subject Hermes. It SHALL define Forman
as one team's leader, Formen as the three leaders for a given subject,
tenant and domain, and xMind as the teams and shared management services.
It SHALL preserve the released layer keys and domain-specific job titles.

#### Scenario: Describe the participants in a review
- **WHEN** a guide addresses one leader, all three leaders or the full management stack
- **THEN** it uses Forman, Formen or xMind respectively
- **AND** it can map the engineering titles PM, CPL and LE to Subject, Tenant and Domain without imposing those titles on other factories

#### Scenario: Different subjects share a tenant
- **WHEN** two subjects have separate teams under one tenant
- **THEN** each reference to the Formen resolves within the stated work context
- **AND** the word imposes no installation-wide limit on agents or teams

### Requirement: Separate connections, eligibility, orchestration and execution

The reference SHALL explain xMesh contracts, connections and evidence
exchange. It SHALL distinguish omniGate admission, Omnigent orchestration,
the omniNode host, the omniWorker Host Manager and individual omniWorkers.
It SHALL retain the established omniWorker product scope and identify
worker profiles, pools, runners, environments, leases, Rings and Connect.
Terminology MUST NOT grant access or imply enrollment, capacity or readiness.

#### Scenario: Describe a worker assignment
- **WHEN** a reader follows an assignment in the Foundry diagram
- **THEN** the reader can identify the eligibility check, worker selection, execution on an omniNode and return of evidence through xMesh
- **AND** a host, manager, worker and runner registration have distinguishable meanings
- **AND** enrollment or receipt of a message alone grants no job authority

#### Scenario: Connect an external system
- **WHEN** a factory connects an application through xMesh
- **THEN** the connection does not make that application a managed Foundry resource
- **AND** authority for a final action stays with the accountable person and enforcement system

### Requirement: Classify workers by function and assignments by execution platform

The reference SHALL use the existing five worker archetypes and diagram
an example path from assignment to review. It SHALL distinguish a worker
from the resources it consults and the evidence it produces. The example
MUST NOT prescribe a fixed task sequence or redefine worker permissions.

#### Scenario: Compare a Dreamer and a Simulator
- **WHEN** a reader compares generation with verification
- **THEN** the Dreamer maps to `generate` and the Simulator to `verify` alongside `frame`, `challenge` and `assemble_for_admission`
- **AND** the reference distinguishes both workers from Dream objects, scenario results, derived databases and authoritative sources
- **AND** hypotheses and simulation results confer no authority to change a truth record or take a final action

#### Scenario: Run the same simulation in two environments
- **WHEN** one approved simulation executes on a Foundry-managed omniNode and another on an independently operated engine through an approved connection
- **THEN** both perform xMuscle work
- **AND** only the first assignment uses Foundry capacity
