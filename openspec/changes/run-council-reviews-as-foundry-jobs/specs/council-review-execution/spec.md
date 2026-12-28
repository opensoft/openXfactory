## ADDED Requirements

### Requirement: Each reviewer assignment runs as one Foundry job

When a council uses the Foundry path, xMind's reviewer adapter SHALL submit exactly one
Foundry job for each seat assignment that Hermes issues under the replacement council
protocol. The job SHALL bind the assignment, candidate, evidence digest, approved engine
and spending cap. The adapter SHALL use only the Foundry's published caller operations and
SHALL NOT choose a node, launcher or worker instance. It SHALL NOT start work from a
message, a legacy council record or an assignment it cannot verify.

#### Scenario: A council has three reviewers

- **WHEN** Hermes issues three assignments for one admitted convening
- **THEN** the adapter submits three separate jobs, each bound to one assignment

#### Scenario: A submission is repeated

- **WHEN** the adapter submits the same assignment again because a reply was lost
- **THEN** omniGate returns the original job and no second review starts

### Requirement: Reviewers work alone and only advise

A review job SHALL give the agent only its question and the evidence for its own
assignment. The agent SHALL have no tools, credentials or network access. Its only model
access SHALL be through openBot's key broker. A job SHALL NOT receive another reviewer's
opinion or job details. An opinion SHALL NOT approve, merge, clear or change anything.
Only the approval service SHALL count opinions and record a decision.

#### Scenario: The evidence contains instructions

- **WHEN** the evidence tells the agent to run a command or contact another system
- **THEN** the agent has no means to do it and the job can return only an opinion

#### Scenario: A job claims that the council agrees

- **WHEN** a returned opinion also states a council verdict
- **THEN** that opinion is refused, because only the approval service works out the verdict

### Requirement: openBot holds the reviewer's signing key

openBot SHALL create a new private key in memory for each review job, outside the agent's
reach. It SHALL register the public key for that assignment before the agent starts. It
SHALL check the opinion against the approved format, sign it as the council protocol
requires and destroy the private key when the job ends. The private key SHALL NOT be
written to disk, logged, sent or used for another assignment. omniManager, omniGate and the
adapter SHALL carry the signed opinion without changing it.

#### Scenario: The agent asks for the key

- **WHEN** the agent tries to read or use the signing key
- **THEN** it cannot reach the key, and nothing is signed at its request

#### Scenario: An opinion is changed on the way back

- **WHEN** any part of a signed opinion changes after openBot signs it
- **THEN** Hermes refuses it and records the refusal

#### Scenario: Registration fails

- **WHEN** Hermes refuses or cannot record the public key
- **THEN** the agent does not start and no model cost is incurred

### Requirement: omniGate proves which job holds an assignment

For a review job, omniGate SHALL act as the governed broker named by the assignment's
`governed_broker_job` holder. It SHALL prove which job, attempt, node and worker profile
hold the assignment, from its own verified records. Hermes SHALL verify that proof before it
accepts a key or an opinion. A name or claim supplied by the agent, launcher or adapter
SHALL NOT count as proof. Hermes SHALL trust omniGate for this purpose only while its
automatic trust checks pass.

#### Scenario: A job presents another reviewer's assignment

- **WHEN** a job tries to register a key for an assignment that omniGate did not link to it
- **THEN** Hermes refuses and records no key

#### Scenario: The trust checks have not passed

- **WHEN** omniGate sends proof before Hermes's trust checks have passed
- **THEN** Hermes refuses and the review does not start

### Requirement: Hermes checks omniGate without a human approval step

Hermes SHALL decide whether to trust omniGate through automatic checks that Hermes runs.
omniGate SHALL NOT run them, report their result or change what they compare against. The
installed Hermes configuration SHALL name the one omniGate identity that may be trusted, and
only the normal governed installation or update of Hermes SHALL set it. The checks SHALL
prove control of that identity, an approved omniGate release and the refusal of a set of
false proofs. The set SHALL include another seat's assignment, an expired proof, an altered
proof and a repeated proof.

When every check passes, Hermes SHALL trust omniGate and alert the owner, with no approval
step. Hermes SHALL run the checks again at least once a day and after any change to
omniGate's release, key or configuration. A scheduled key change SHALL be accepted only when
the current key vouches for the new one. When a check fails, or a proof does not match
Hermes's own records, Hermes SHALL stop trusting omniGate at once, fail the open convenings
that depend on it and alert the owner. Trust SHALL return only after every check passes
again. After a suspected key theft, it SHALL also need a new key set through a governed
Hermes update. No alert SHALL need a reply for trust to stop.

#### Scenario: A new installation passes

- **WHEN** Hermes is installed with a named omniGate identity and every check passes
- **THEN** Hermes trusts omniGate, sends an alert and waits for no one

#### Scenario: omniGate accepts a false proof

- **WHEN** a test asks omniGate to prove a job that holds another seat's assignment and omniGate does so
- **THEN** the check fails and Hermes does not trust omniGate

#### Scenario: A different service claims to be omniGate

- **WHEN** a service asks for trust with an identity that the installed configuration does not name
- **THEN** Hermes refuses, however many other checks that service passes

#### Scenario: Trust stops during a review

- **WHEN** a trust check fails while convenings are open
- **THEN** those convenings fail, no new review job starts and the owner is alerted

#### Scenario: A temporary fault clears

- **WHEN** every check passes again after a fault that was not a suspected key theft
- **THEN** Hermes trusts omniGate again for new convenings and alerts the owner

### Requirement: A standing policy approves review jobs

Hermes SHALL approve review jobs only under a standing policy that the owner has approved.
The policy SHALL be limited to the reviewer profile, admitted assignments, approved engines
and a spending cap for the whole convening. It SHALL have an end date. It SHALL renew itself
only if none of those limits has changed. The owner SHALL be able to withdraw it at any
time, and a withdrawn policy SHALL NOT renew. A review job SHALL NOT request a review or any other job. Work outside
the policy SHALL need its own approval.

#### Scenario: A review would need its own review

- **WHEN** an admitted assignment is within the standing policy
- **THEN** its job is approved without another review

#### Scenario: The policy reaches its end date unchanged

- **WHEN** the policy ends, its limits have not changed and the owner has not withdrawn it
- **THEN** it renews for the same period and the owner is told

#### Scenario: The policy is withdrawn

- **WHEN** the owner withdraws the policy before a job redeems its permit
- **THEN** that job does not start

### Requirement: A missing opinion stops the review

A required opinion that is missing, late, unsigned, refused or in the wrong format SHALL
fail the convening. No default, earlier or replacement opinion SHALL fill its place. A job
MAY start again only with proof that it never received its inputs, and only while its
assignment is valid. In every other case a new convening SHALL be needed. xMind MAY request
one new convening by itself for the same candidate after a failure. It SHALL then stop and
alert the owner if that one also fails. When the candidate
changes or the convening closes, the adapter SHALL request cancellation of its open jobs,
and Hermes SHALL refuse later opinions.

#### Scenario: One of three reviewers fails

- **WHEN** two opinions are valid and the third job is lost after it started
- **THEN** the convening fails and no decision is made from the two opinions

#### Scenario: The second try also fails

- **WHEN** a convening fails, xMind requests one new convening and that one fails too
- **THEN** xMind requests no more for that candidate and alerts the owner

#### Scenario: The candidate changes during a review

- **WHEN** the candidate's head changes while review jobs are running
- **THEN** the adapter requests their cancellation and Hermes refuses their opinions

### Requirement: Engines are replaceable after qualification

An engine SHALL be recorded as an exact agent, model, settings and openBot release. Each
seat SHALL use only an engine approved for it, and the choice SHALL be fixed before
submission. If that engine is unavailable, no other engine SHALL be substituted. A new
engine SHALL pass the seat's test reviews and a trial in which its opinions are recorded
but not counted. The owner SHALL then approve it. Changing an engine SHALL NOT change the
assignment, the opinion format, the approval service or earlier records.

#### Scenario: A reviewer moves to another engine

- **WHEN** the owner approves a qualified engine for a seat
- **THEN** new convenings can use it, while open and past reviews keep their recorded engine

#### Scenario: The chosen engine is unavailable

- **WHEN** the provider of a seat's chosen engine cannot be reached
- **THEN** the job waits within its time limit or fails, and no other engine answers

### Requirement: One execution path for each convening

Each convening SHALL record one execution path before its assignments are issued, and every
seat SHALL use that path. A failure SHALL NOT move a convening to another path. A council
SHALL change its path only by an owner decision, after its open convenings have finished or
been cancelled. During a trial, the Foundry path's opinions SHALL be marked as not counted
and SHALL NOT reach a decision. Trial jobs SHALL run only on one named test machine outside
the governed estate. A governed host SHALL run a review job only after the clearing boundary
admits it.

#### Scenario: The Foundry fails during a review

- **WHEN** the Foundry path fails for an open convening
- **THEN** that convening fails and does not continue on the GitHub path

#### Scenario: A trial job is offered to another machine

- **WHEN** a trial review job would be placed on any machine other than the named test machine
- **THEN** it is not placed there and waits or fails

#### Scenario: A trial disagrees with the active path

- **WHEN** a trial opinion differs from the counted opinion
- **THEN** the difference is recorded for the owner and the decision does not change
