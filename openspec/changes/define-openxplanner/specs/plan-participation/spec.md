## Purpose

Give each layer its own planner, and let the people that a plan depends on do their own steps and
report how they are going.

## ADDED Requirements

### Requirement: Each layer has its own planner

Every plan SHALL belong to exactly one layer of one installation.

| Planner | Holds |
| --- | --- |
| **Subject** | Plans for one subject, such as a patient, a project or an advertiser |
| **Tenant** | The organization's own plans, such as compliance, protocol checks, security and logistics |
| **Domain** | The library of templates, protocols and model standing orders, and the plans to keep it current |

The subject planner SHALL offer a filter from one subject to all subjects. The tenant planner SHALL
NOT list subjects' plans. The three planners SHALL use the same plan format and the same rules.

#### Scenario: A clinician looks at every patient
- **WHEN** a clinician sets the subject planner's filter to all patients
- **THEN** it shows the plans of every patient that this clinician may see, and no others

#### Scenario: A clinic plans an audit
- **WHEN** a clinic prepares for a security audit
- **THEN** that plan is in the tenant planner, and no patient's plan shows it

### Requirement: A filter gives no extra access

A planner SHALL show only the plans that the viewer is already allowed to see, and SHALL NOT reveal
that others exist. A participant SHALL see its own steps in a plan that is or was active, and only
those other parts of the subject's plan that the subject's consent allows. An agent that works for
one subject SHALL NOT use the filter to read another subject's plan.

A subject's plan SHALL be that subject's private record, with the same consent, access and retention
rules as the subject's other private records. It SHALL refer to records in other systems and SHALL
NOT copy them. A message between parts SHALL carry the plan's and the step's ID and SHALL NOT carry
private details that the receiver does not need.

#### Scenario: A patient's agent asks about all patients
- **WHEN** an agent that serves one patient asks for the plans of all patients
- **THEN** it gets only its own patient's plans

#### Scenario: A caregiver opens the plan
- **WHEN** a patient's consent lets a caregiver see appointments and nothing else
- **THEN** the caregiver sees the appointments and the caregiver's own steps

### Requirement: The domain library permits nothing by itself

The domain library SHALL hold versioned templates, protocols and model standing orders. A template
SHALL become a plan only when a plan owner completes and submits it.

A model standing order SHALL permit nothing until the tenant's accountable person approves the
tenant's own version. That person SHALL state in the approval that the version is not looser than the
model, and SHALL record each difference. The domain SHALL NOT approve it for the tenant. A step that
relies on a standing order SHALL name the tenant's version, and SHALL be released only while that
version is in force.

When a template or model changes, the owners of the open plans that use it SHALL be told. Those
plans SHALL NOT change by themselves. When the domain withdraws one for safety, the steps that
depend on it SHALL be held. A tenant's version that was made from it SHALL NOT be in force until the
tenant's accountable person has confirmed or replaced it.

#### Scenario: A clinic adopts a standing order
- **WHEN** the medical domain publishes a model standing order for vaccine screening
- **THEN** no clinic may act on it until that clinic's medical director approves the clinic's own version

#### Scenario: A clinic has no medical director
- **WHEN** a clinic has nobody who may approve a standing order
- **THEN** no standing order is in force there, and each case goes to a clinician

#### Scenario: A template is withdrawn for safety
- **WHEN** the domain withdraws a treatment template for safety while twelve patients have plans made from it
- **THEN** the steps that depend on it are held, and those marked unsafe to stop go to the named clinician at once

### Requirement: A tenant plan can start plans for subjects

A tenant plan MAY ask for a plan for each subject that matches a rule, such as "takes this
medicine". The subject planner SHALL find those subjects, and the tenant plan SHALL NOT hold their
names. Each of those plans SHALL belong to its subject, and SHALL follow that subject's consent and
its own approval.

The tenant plan SHALL see only how many subjects are in each state, and never the content of their
plans. Each factory SHALL set the smallest number that may be shown. A smaller number SHALL be
joined with others until nobody can work out who it is. When all of its subjects together are fewer
than that number, the tenant plan SHALL show only whether any are still open. A person who needs the
content SHALL open it in the subject planner, under their own access.

A subject that cannot be reached, or has given no consent for this use, SHALL go to the person that
the tenant names. The tenant plan SHALL NOT count such a subject as finished until that person
records how it was settled.

#### Scenario: A medicine is recalled
- **WHEN** a clinic's recall plan affects 40 patients
- **THEN** each patient gets a plan of their own, and the clinic's plan shows how many are finished

#### Scenario: Only one patient declined
- **WHEN** 39 patients are finished and one has declined
- **THEN** the clinic's plan shows that some plans are still open, and does not show that one declined

#### Scenario: A patient in a recall cannot be reached
- **WHEN** the recall finds a patient who has given no consent for messages
- **THEN** a named clinician handles that patient, and the recall stays open until it is settled

### Requirement: A participant acts for the subject

A **participant** SHALL be a person who takes part in a plan for the subject: the subject itself, or
someone who acts for it. A subject that cannot act, such as a project or a device, SHALL have at
least one participant before its plan has a participant step. The plan SHALL record on what basis
each participant acts: direct, guardian, delegated or court-ordered, as the consent rules define
them.

Taking part SHALL NOT give a person a right to approve, or to see more than the subject's consent
allows. When a participant's basis ends or is withdrawn, that person SHALL lose access at once and
their open steps SHALL be held until another participant agrees to them.

#### Scenario: A parent acts for a child
- **WHEN** a parent takes part in a child's plan as guardian
- **THEN** the plan records that basis, and the parent sees what a guardian of that child may see

#### Scenario: A caregiver's authority ends
- **WHEN** a caregiver who gives a patient a medicine is no longer allowed to act for the patient
- **THEN** the caregiver loses access at once, and a medicine marked unsafe to stop goes to the named clinician

#### Scenario: A laptop needs a restart
- **WHEN** a plan for a laptop needs someone to restart it
- **THEN** the person who uses the laptop is the participant

### Requirement: A participant step is a request

A participant step SHALL be a request to a person and SHALL NOT be sent as a job. It SHALL reach the
participant through the app that the factory names, by way of openXbridge. It SHALL say in plain
words what to do, by when and why.

Every instruction to a participant SHALL use the words of the approved plan, or of a recorded
decision about an urgent answer. An AI agent MAY ask how it is going, and SHALL NOT add or change an
instruction or give advice of its own.

A participant step SHALL start only when the participant has agreed to it. The approval of the plan
SHALL NOT stand in for that agreement. The participant MAY decline or stop at any time without
giving a reason. Silence SHALL NOT count as agreement, as a refusal or as done.

Each participant step SHALL be in one of these states:

| State | Meaning |
| --- | --- |
| **Asked** | The request was sent and there is no answer yet |
| **Agreed** | The participant said yes, and the step is under way |
| **Declined** | The participant said no |
| **Stopped** | The participant agreed and later stopped |
| **No answer** | The reminders ran out |
| **Held** | A hold applies |
| **Ended** | The team ended the request |
| **Reported done** | The participant said that it is done |
| **Confirmed** | A record from another source shows that it is done |
| **Not met** | The time ran out before enough was done |

Each step SHALL state whether it needs a report or a confirmation. A report SHALL NOT be shown as
confirmed. A step MAY repeat. It SHALL then state how often, until when and how many times count as
done.

#### Scenario: A patient takes a medicine for ten days
- **WHEN** a step asks a patient to take a medicine every day for ten days, nine of ten count as done, and the patient reports eight
- **THEN** the step is "not met", and the plan shows eight reported days and none confirmed

#### Scenario: A participant says no
- **WHEN** a patient declines one step
- **THEN** the steps that come after it keep waiting, the others continue, and the plan owner is told

### Requirement: A participant never has two versions of a request

When a new version changes a participant step, the old request SHALL be ended and the new one sent in
the same message. The message SHALL say plainly what changed. The app SHALL show only the current
request and SHALL keep the old one as history. The changed step SHALL need the participant's
agreement and SHALL start a new count. The old count SHALL stay on record. When the old step is
marked unsafe to stop, the message SHALL also say what to do until the participant answers, in words
that the approver of the plan has seen, and no answer SHALL count as urgent.

When the changed step is not ready yet, such as a new dose that needs a test first, the old request
SHALL be treated as dropped, and the new one SHALL follow when it is ready. The rules for holds say
when a dropped step that is unsafe to stop goes to a person at once.

When a step is dropped, or its plan is finished or stopped, the participant SHALL be told that the
request has ended, except where the step is marked unsafe to stop. When the app does not confirm that
it shows the change in the time that the step allows, the person that the tenant names SHALL contact
the participant.

#### Scenario: A dose changes on day five
- **WHEN** an approved new version changes a patient's dose on day five
- **THEN** one message ends the old dose and asks the patient to agree to the new one, and the app no longer shows the old dose as current

#### Scenario: The patient's phone is off
- **WHEN** the app cannot confirm that it shows the new dose in the time that the step allows
- **THEN** the person that the clinic named contacts the patient

#### Scenario: The new dose needs a test first
- **WHEN** a new version changes a medicine that is unsafe to stop, and the new dose waits for a blood test
- **THEN** the patient is told what to do until then, in words that a clinician approved with the new version or decides at once

### Requirement: The team checks progress with the participant

Each participant step SHALL have a **progress check** that states when to ask, through which app, who
reads the answer, how many reminders are allowed and what happens when nobody answers. Checks SHALL
follow the participant's communication preferences. Checks for the same participant about the same
subject SHALL be combined where possible, and checks about different subjects SHALL NOT be combined.
Each check SHALL be kept as a follow-up record with an owner, a due time and the evidence that
closed it.

The team MAY use an AI agent to ask and to summarize. The participant's own words SHALL be kept.

#### Scenario: Two plans ask the same patient
- **WHEN** two plans for one patient have progress checks on the same morning
- **THEN** the patient gets one message with both questions

#### Scenario: One parent has two children
- **WHEN** a parent takes part in the plans of two children
- **THEN** each child's questions come in a message of their own

#### Scenario: Reminders run out
- **WHEN** a patient has not answered after the allowed reminders
- **THEN** the step becomes "no answer", no more reminders are sent, and the plan owner is told

### Requirement: An urgent answer reaches a person at once

Each factory SHALL publish the answers and the measured values that count as urgent. A step SHALL be
able to mark a refusal, a stop or silence as urgent too, and each factory SHALL publish the kinds of
action that must carry that mark. Every answer SHALL be checked against the list as soon as it
arrives. An answer or a measured value that might mean harm but is not clear, or that cannot be
checked in the time that the factory sets, SHALL count as urgent. When many answers cannot be
checked at once, they SHALL go out as one alert for each tenant. An AI agent MAY raise the urgency
of an answer and SHALL NOT lower it.

An urgent answer SHALL go at once to the person that the tenant names, and SHALL NOT wait for the
plan, a council or a reminder. Each tenant SHALL keep an ordered list of people that covers every
hour in which its participant steps are open. When a person does not confirm in the time that the
factory sets, the answer SHALL go to the next one. The last entry SHALL be a contact that always
answers, such as an on-call service.

Every request that could lead to harm SHALL also tell the participant how to get emergency help, and
SHALL say that the app is not an emergency service. Each factory SHALL publish the kinds of action
that could lead to harm, and how often a tenant must test its list. A tenant SHALL test its list
after every change too. It SHALL NOT start a step that could lead to harm while its list is
incomplete, its test is overdue or its last test failed.

#### Scenario: A patient reports a bad reaction
- **WHEN** a patient answers a progress check with a reaction that the medical list marks as urgent
- **THEN** the clinician on the clinic's list is told at once, without waiting for the plan

#### Scenario: A patient refuses insulin
- **WHEN** a patient declines a step whose refusal is marked urgent
- **THEN** the refusal goes to the clinician on the clinic's list at once, and not only to the plan owner

#### Scenario: An answer is not clear
- **WHEN** a patient writes "I feel strange since yesterday" and the list does not settle what that means
- **THEN** it counts as urgent, and a person reads it

#### Scenario: Nobody on the list confirms
- **WHEN** the first two people on a clinic's list do not confirm in time
- **THEN** the answer goes to the on-call service, and the record shows each attempt

#### Scenario: The list is out of date
- **WHEN** a clinic changes its on-call service and has not tested the list since
- **THEN** no new step that could lead to harm starts there until the test passes

### Requirement: Other systems keep their own records

When a step depends on a record in another system, such as an appointment or an order, the plan SHALL
point to that record. The system that owns it SHALL stay the source of its status. When the plan and
that system disagree, the owning system SHALL be right and the plan SHALL be updated. When that
system cannot be reached, the step SHALL show its last known status and when it was read, and SHALL
NOT count as done.

#### Scenario: A patient moves an appointment
- **WHEN** a patient's visit is moved in the practice system
- **THEN** the plan shows the new time and keeps no separate copy of the appointment
