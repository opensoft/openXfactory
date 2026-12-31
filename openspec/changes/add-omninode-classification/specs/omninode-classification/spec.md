# omninode-classification — Spec Delta

## ADDED Requirements

### Requirement: Machines that offer capacity are named omniNode
A machine that offers compute capacity to the xFactory system SHALL be called an omniNode, whoever owns it. The name omniWorker SHALL continue to mean the worker-host software installed on a machine. Existing machine keys that use `omniworker` MUST NOT be renamed by this requirement.

#### Scenario: One machine carries both names correctly
- **WHEN** a document describes a computer running the worker-host software
- **THEN** it calls the computer an omniNode and the software omniWorker

### Requirement: Every omniNode records owner, use and administrator
Each omniNode SHALL have one record, keyed by its existing host identifier, that states `owner` as `ours` or `donated`, `use` as `dedicated` or `shared`, and `admin` as `ours`, `owner` or `both`. The operating organization SHALL approve the record, and a value reported by the host itself MUST NOT be accepted as approval. A machine with a missing or incomplete record MUST be treated as `donated` and `shared`.

#### Scenario: An organization workstation also runs CI
- **WHEN** a machine owned by the organization is used daily by a person and also runs jobs
- **THEN** its record states `owner: ours` and `use: shared`

#### Scenario: A donor gives a whole machine
- **WHEN** an outside contributor sets a machine aside for xFactory work and grants administrator access while keeping their own
- **THEN** its record states `owner: donated`, `use: dedicated` and `admin: both`

#### Scenario: A machine has no approved record
- **WHEN** a machine is found without a complete approved record
- **THEN** it is treated as `donated` and `shared` until the record is approved

### Requirement: Donated omniNodes never receive private work
A donated omniNode MUST NOT receive private-repository content, customer data or secrets, whatever its `use` or `admin` value. It SHALL receive only public or expressly released non-sensitive inputs. An `ours` record SHALL NOT by itself authorize work, and existing release, trust-tier and lane checks MUST still pass.

#### Scenario: Administrator access does not raise trust
- **WHEN** a job from a private repository could run on a donated machine that the organization fully administers
- **THEN** the job is refused on that machine

#### Scenario: Ownership transfers to the organization
- **WHEN** control of the hardware and its account passes to the organization and the approved record changes to `owner: ours`
- **THEN** this requirement no longer refuses private work on that machine

### Requirement: Runner groups separate ownership and labels show use
Runners on `ours` and `donated` omniNodes MUST be in different runner groups, and a group holding a donated runner MUST NOT admit a private repository. Each runner SHALL carry a label showing whether its omniNode is dedicated or shared. A label MUST NOT grant access or change the owner classification.

#### Scenario: A donated runner is registered
- **WHEN** a runner on a donated omniNode is registered
- **THEN** it joins a group that admits no private repository

#### Scenario: A job needs a dedicated machine
- **WHEN** an eligible job requests the dedicated label
- **THEN** only runners on dedicated omniNodes in a group the repository can use are candidates
