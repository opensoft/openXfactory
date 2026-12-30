## ADDED Requirements

### Requirement: The team plans across jobs

A factory's own team SHALL decide how an approved goal is split into steps, and what each one must
produce. A worker SHALL decide how to do the work inside its own step, and SHALL NOT add, drop or
reorder steps of the plan. A worker MAY draft a plan or suggest a change to one, and the plan owner
SHALL answer for what is submitted.

An execution lead role that a factory already names for splitting up work MAY be the plan owner when
it acts on the team. This requirement SHALL NOT change who decides scope, priority, architecture or
when work happens. Where another role decides the order of goals or features, such as the Project
Manager, the plan SHALL follow that order, and the plan owner SHALL order only the steps that the
role left open.

#### Scenario: A worker finds that a step needs more work
- **WHEN** a worker finds that its step needs a second job
- **THEN** it reports this to the plan owner and does not start that job itself

#### Scenario: A worker plans its own step
- **WHEN** a coding worker breaks its one feature into a task list
- **THEN** the list needs no change to the plan, as long as the work stays inside the step's limits

#### Scenario: The plan would exceed the approved goal
- **WHEN** the plan owner finds that the goal cannot be met within its approved scope
- **THEN** the owner asks for a new approval of the goal, and does not widen the plan

#### Scenario: The plan owner prefers another order
- **WHEN** the Project Manager has decided that feature A comes before feature B, and the plan owner wants B first
- **THEN** the plan keeps A first unless the Project Manager changes it

## MODIFIED Requirements

### Requirement: Domain execution role instantiation
Each DomainxFactory SHALL instantiate its execution lead roles — the
domain-side counterparts that break down one step of an approved plan,
implement, verify, integrate, and secure approved work — in its own documentation, declared as a
specialization of the neutral model.

#### Scenario: Engineering roles are defined
- **WHEN** software engineering execution roles are defined or revised
- **THEN** the canonical text lives in `codexFactory/docs/engineering-roles-and-authority.md`
- **AND** codexFactory's stack.yaml declares `specializes` for the roles model

#### Scenario: Another domain instantiates roles
- **WHEN** a non-engineering DomainxFactory defines its execution roles
- **THEN** it follows the same pattern in its own repository and MUST NOT edit the neutral model to add its roles

### Requirement: Interrupt legality
A human interrupt SHALL be legal only on containment failure — the situation actively deteriorates while parked AND no agent can contain it within its declared permissions — and MUST cite one of the enumerated interrupt classes: suspected live secret or credential exposure beyond agent revocation authority; evidence of active unauthorized access to governed systems; an irreversible external action already in flight that must be halted and that no agent holds authority to halt; a risk of serious harm to a person, shown by an answer or event in a governed plan. For that last class, both conditions of this test SHALL count as met whenever the `work-planning`, `plan-choice` or `plan-participation` rules make the answer or event urgent, and only then. Such an answer SHALL NOT be treated as an ambiguity that parks.

#### Scenario: Containment failure test is conjunctive
- **WHEN** a situation deteriorates but an agent can contain it within its own permissions (revert, block, disable a workflow)
- **THEN** the agent contains it and the decision parks
- **AND** no interrupt is issued

#### Scenario: Uncited interrupt is a violation
- **WHEN** a human interrupt is issued without citing an enumerated interrupt class in its audit record
- **THEN** the interrupt itself is recorded as a policy violation

#### Scenario: Class list grows only by proposal
- **WHEN** a genuine containment failure does not match an enumerated class
- **THEN** the interrupt is legal under the conjunctive test and its audit record MUST propose the missing class through the change process

#### Scenario: A participant may be harmed
- **WHEN** a patient's answer in a governed plan is on the published urgent list, or might mean harm and is not clear
- **THEN** the interrupt is legal, cites the class for serious harm to a person, and goes to the people that the tenant named

#### Scenario: A participant is only late
- **WHEN** a participant has not answered and no rule makes that silence urgent
- **THEN** no interrupt is issued, and the plan owner is told in the normal way
