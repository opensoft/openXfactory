## Purpose

Run each team's agents as lasting workers whose identity and limits do not depend on the program
that runs them.

## ADDED Requirements

### Requirement: Every xMan is an omniXworker

Each xMan SHALL be an omniXworker, and its worker record SHALL be the master for its ID, role,
limits, approved memory and history. The owning factory SHALL keep that record. openXteams MAY
publish shared role definitions, and a definition SHALL NOT carry a worker ID. The rules for
worker identity and learning SHALL apply to every xMan. This requirement SHALL take effect only
when those rules are ratified.

The adapter SHALL build what an agent program needs from the record for each job. A Hermes
profile SHALL be such a copy and SHALL NOT be the master. Role, authority and limits SHALL be
enforced outside the agent program. A new memory or skill SHALL return only as a suggestion and
SHALL NOT change the record by itself.

#### Scenario: A profile is lost
- **WHEN** the machine that holds an xMan's Hermes profile is wiped
- **THEN** the adapter builds the profile again from the worker record, with the same ID and approved memory

#### Scenario: Hermes teaches itself a skill
- **WHEN** Hermes writes a new skill during a job
- **THEN** the skill is at most a suggestion, and the next job starts without it unless it was approved

#### Scenario: A profile claims more authority
- **WHEN** text in a profile says that the xMan may approve its own work
- **THEN** the approval is still refused, because the limit is enforced outside the profile

### Requirement: Hermes Agent runs inside our limits

While Hermes Agent runs an xMan, the adapter SHALL hold its own changes to memory and skills
apart from the record, keep its scheduler off and keep its helper agents off or within the job's
limits. The worker SHALL run in the sandbox that the job requires. A Hermes profile SHALL count
as an exact configuration, and SHALL pass its skill and behavior tests before it does real work.
A Forman SHALL NOT accept the tests of a configuration that it runs on. The owner SHALL decide
those.

#### Scenario: Hermes tries to schedule work
- **WHEN** an xMan tries to start a scheduled job inside Hermes
- **THEN** nothing starts, because jobs start only through omniXgate

#### Scenario: A Forman's own configuration is tested
- **WHEN** the Domain Forman's Hermes profile has finished its tests
- **THEN** the owner accepts or refuses the result, and the Domain Forman does not

### Requirement: A team job reaches the right xMan

openXteams SHALL submit a team job with the installation, the team, the subject when there is one,
and the role that it needs. It SHALL NOT name a node or a worker. The job SHALL be matched only to
a worker whose record belongs to that exact installation, team and subject and holds that role.
omniXgate SHALL pick the node, and omniXmanager SHALL pick the worker there. When no worker
matches, the job SHALL wait or be refused, and SHALL NOT go to a similar worker of another team.

#### Scenario: Two subjects have similar Formen
- **WHEN** a job names subject A's Forman, and a node has only subject B's Forman with the same skill
- **THEN** that worker is not used, and nothing of subject B's memory is opened

### Requirement: A standing policy allows team jobs

Team jobs SHALL run under a standing policy that the owner has approved. The policy SHALL name the
teams, roles, approved configurations and kinds of work, and SHALL have a spending cap and an end
date. It SHALL renew by itself only if none of those limits has changed. The owner SHALL be able
to withdraw it at any time, and a withdrawn policy SHALL NOT renew. No team SHALL approve or
change such a policy, for itself or for another team.

A team job outside the policy SHALL go to a person and SHALL NOT go to a team. When the Foundry is
unavailable, a new request SHALL wait or go to a person.

#### Scenario: A job exceeds the policy
- **WHEN** a Forman's job would exceed the spending cap
- **THEN** a person decides it, and no team job is started to approve it

#### Scenario: The policy ends
- **WHEN** the policy reaches its end date after one of its limits has changed
- **THEN** new team jobs wait until the owner approves a new policy

#### Scenario: One team approves another's policy
- **WHEN** the Domain team tries to approve the policy for a Tenant team's jobs
- **THEN** the approval is refused
