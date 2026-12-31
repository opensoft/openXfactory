# Design: openXplanner

Status: draft

## What it is

openXplanner turns an approved goal into a checked plan, and tracks that plan until the goal is
met. It does not decide what the steps should be. The factory's team does that.

| Part | Its job for a plan |
| --- | --- |
| **openXteams** | Takes the goal, tracks the request and sends each job. Its team writes the plan. |
| **openXplanner** | Holds the plan, checks it, adds the required checks and says which step is ready |
| **openXcouncil** | Advises on the plan when a rule asks for it |
| **openXapproval** | Approves the goal, the plan and each job, often by a standing policy |
| **openXrecord** | Keeps every version, approval and result |
| **xMesh** | Carries jobs to xMuscle, and requests and actions to outside systems |
| **omniXgate** | Takes each job, picks the machine and tracks the attempts |

## The three planners

| | Subject | Tenant | Domain |
| --- | --- | --- | --- |
| **Holds** | Plans for subjects, filtered from one to all | The organization's own admin plans | Templates, protocols and model standing orders |
| **medXfactory** | Patients | Compliance, protocol checks, security, logistics | Standard-of-care templates |
| **codeXfactory** | Projects | Licences, access, audits | Coding standards, feature templates |
| **adXfactory** | Advertisers and their campaigns | Staffing, contracts, ad account access | Claim rules, launch templates |
| **opsXfactory** | Devices, services and people | On-call rota, suppliers, audits | Runbooks, maintenance templates |

They feed each other. A domain template becomes a subject's plan. A tenant plan, such as a recall,
can ask for a plan for each subject that it affects.

## How a goal becomes work

1. A goal reaches openXteams, and openXapproval approves it. openXteams checks for a
   [fixed method](../../specs/crystallization-dispatch/spec.md) first. If one fits, no plan is needed.
2. The plan owner writes the plan, often from a template. A worker may draft it as a job.
3. openXplanner checks the plan and adds the checks that the rules require. If the goal has several
   possible plans, the team estimates how each would go, and a person chooses one.
4. A council advises, if a rule asks for it, and openXapproval approves that exact version.
5. Each time a step becomes ready, openXplanner checks the approvals, rules and limits again and
   saves the release. openXteams then sends it.
6. When every step is done, the result is accepted by the role that the goal names, or by a standing
   policy.

## Who takes part

The subject of a plan is not always able to act. So the plan names a participant: the subject, or a
person who acts for it.

| Factory | Subject | Example participant | Example step |
| --- | --- | --- | --- |
| medXfactory | Patient | The patient, a parent or a caregiver | Take a medicine, log symptoms |
| codeXfactory | Project | The project owner | Try the release |
| adXfactory | Advertiser | The brand manager | Supply product facts |
| opsXfactory | Laptop | The person who uses it | Restart it |

## The medical example

One patient's plan touches four other systems. The plan points to their records and copies none.

| System | What the plan uses it for |
| --- | --- |
| [openChart](https://github.com/opensoft/openChart) | Care plans, orders, medicines and results |
| [openPractice](https://github.com/opensoft/openPractice) | Appointments and billing |
| [openHealthHub](https://github.com/opensoft/openHealthHub) | Passing information between the two |
| HealthLinc | Showing patients their steps and asking how they are going |

A clinical care plan in openChart stays the clinical record. The patient's plan here is about who
does what next, and it links to that care plan. These connections are separate work in each product.

## Decisions

### 1. The team writes the plan

Planning a software change and planning a patient's care need different expertise. If the shared
part did the thinking, it would need to know every field. The team already does. openXplanner's
checks give the same answer every time, so the same plan always passes or fails the same way.

### 2. A plan covers whatever leaves one worker's hands

Anything that needs a second job, a check, a decision, a participant or another factory is a step.
Everything smaller belongs to the worker. In codeXfactory, a step is usually one feature, and the
worker's own Speckit task list is inside it.

### 3. Two approvals, but not two people

Approving the goal says that the work is worth planning. Approving the plan says that this is an
acceptable way to do it. The Foundry also needs an approval for each job. A standing policy can give
all of them, so routine work runs through. It cannot replace an approval that a rule reserves for a
person, such as a clinician.

### 4. Check again at every step

A plan can run for months, so its approval is not enough. The goal may be withdrawn or a rule may
change. openXplanner checks both before each release. A check that a new rule adds only makes the
plan stricter, so it needs no new approval.

### 5. Save first, then send

Every release is saved with a fixed job ID before it is sent. After a crash the same job is sent
again, and omniXgate recognizes the ID. The Foundry's rules already hold a job whose outcome is
unknown, so a replacement step waits until the old job is closed.

### 6. A participant is not a worker

A worker is given a job. A participant is asked, and can say no. So their steps are requests, silence
means nothing, and "the patient said so" is kept apart from "a record confirms it".

This document says **progress check** and not "check-in", because a worker's check-in and a patient's
arrival at a clinic already use that word.

### 7. Stopping can hurt too

Usually the safe answer to a problem is to stop. For some medicines it is not. So a step can be
marked unsafe to stop, and then a hold does not end it quietly. It is handled like an urgent answer,
so it reaches a clinician even when the first one is asleep. The clinician decides how to continue
or stop, and nothing restarts the old instruction behind their back. A stuck refill counts too. The
patient can still stop at any time.

A hold ends only when its cause is gone, or when an approved new version no longer needs whatever
was withdrawn. After withdrawn consent or a safety withdrawal, a person must approve that version, so
that nobody frees the step just by deleting the reference.

### 8. An urgent answer may interrupt a person

The ratified rules let an agent interrupt a person only for reasons on a closed list, so that people
are not worn out by alerts. Harm to a person is not on it. This change adds it, and keeps it narrow:
it applies only when the rules in this change call something urgent. The factory writes the list of
answers. The tenant names the people, because it knows who is on duty.

### 9. A changed request replaces the old one

If a dose changes, two instructions side by side are dangerous. One message ends the old request and
asks about the new one, and a person makes contact when the app cannot confirm the change.

### 10. Changes outside the factory are steps of their own

The Foundry's draft does not let a job change an outside service. It returns what it proposes. So a
merge or a sent message is an action step, with its own approval, done by the system that the
factory already uses for it.

### 11. A model standing order is not a standing order

A standing order lets staff act without asking each time, so someone who is accountable at that
clinic must approve it. The domain can keep the best model for all clinics, and each clinic approves
its own version, which can be stricter. This follows the existing rule that the stricter policy wins.

### 12. openXplanner is a package, not a service

The owner chose the first five services on December 29, 2026, and this is not one of them.
openXteams already runs all the time, so it calls openXplanner when something happens or a time is
reached. openXplanner has no database that could disagree with the records.

### 13. Three trackers, with no overlap

| Question | Answered by |
| --- | --- |
| What happened to my request? | openXteams |
| Which steps are done, and what is next? | openXplanner |
| Which attempt is running, and is it closed? | omniXgate |

### 14. The shared formats start in openXfactory

The ratified rules for [moving contracts](../move-contracts-to-components/proposal.md) say that a
new shared contract starts here unless its family has already moved. Each factory's own plan format
then gains the shared fields.

### 15. A planning tool only drafts

Some tools already plan work. [Hermes
Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban), for example, has a
board where a model can split an idea into linked tasks, and a runner that starts them. That is
useful for a first draft. This is Hermes Agent, and not the Hermes approval service.

It does not fit as the plan itself. Its runner is on by default and would start work that omniXgate
never saw. Its documentation says that it is meant for a single computer, and that tenants on one
board are only a soft filter. So a plan owner may draft with it, and an adapter turns the draft into
our format. Turning the runner off is not enough, because a command can still start tasks. That is
why the tool also gets no access to submit a job.

Three of its ideas are worth keeping: stop after two failed starts in a row, name the reason for a
wait, and record each attempt with how it ended. omniXgate keeps the attempts, as the Foundry's draft
already says.

### 16. The team judges, and xMuscle does the work

The owner agreed to this split on December 30, 2026. The plan owner asks these questions about each
piece of work, and stops at the first yes:

| Question | Then |
| --- | --- |
| Does a fixed method already do it? | Use that method |
| Must a person do or decide it? | A participant step or a decision |
| Does it change something outside? | xMuscle prepares it, and an action step makes the change |
| Does it produce finished work, or need powerful tools? | A job marked xMuscle |
| Is it mainly long or heavy work? | A job marked xMuscle |
| Is it a judgement within a team role? | A job marked team, or a check |
| Is it still unclear? | Split it. If it cannot be split, a job marked xMuscle |

For example, when adXfactory launches a campaign, the team chooses the audience and the message.
xMuscle makes the ads and tests the links. An action step publishes them.

The mark is about who is responsible, not about machines. An xMan is a worker too, so a team job
also goes through omniXgate. It is a short job with few tools.

### 17. Compare first, then choose, then approve

Often there is more than one good way to reach a goal. A patient with high blood pressure might
start with exercise, a medicine or a specialist. So a goal can have several possible plans.

| Step | Who does it |
| --- | --- |
| Write the possible plans | The plan owner |
| Estimate how each would go | The team or a job |
| Check what a patient will see | A clinician |
| Choose one | The person that the goal names, such as the patient |
| Approve it | The approval service, as for any plan |
| Compare real results with the estimate | openXplanner shows both |

openXplanner does not run the simulation, because then it would have to judge plans. It keeps the
result and marks it as an estimate. A score can help, but it can also hide a serious risk, so the
risk is shown beside it.

Routine work has one plan and nothing to choose, so nobody is asked. When the active plan falls
behind, nothing switches by itself. Someone picks a replacement from the plans that were set aside,
after they are checked again with today's values. It is approved while the old plan still runs, so
any gap in a patient's treatment is short.

This document says "set aside" for a plan that is kept for later, because a step that is "held" has
been stopped for a reason such as withdrawn consent. An archived plan can be brought back while the
goal is open, but only after the same new checks. A plan that has already run is copied into a new
one instead. If a plan was dropped for safety, or a person refused or withdrew its approval, a person
has to approve it when it returns.

Once a patient has been offered several plans, the choice stays with the patient. The team cannot
take the others away without a reason that the patient hears.

## Text that changes

After ratification, these lines change to match. Nothing is edited by this draft.

| Document | Today | Becomes |
| --- | --- | --- |
| [Roles and authority](../../../docs/roles-and-authority.md) | "Domain Omnigent decides how approved domain work is decomposed, assigned, checked, and prepared for admission." | The factory's team decides how approved work is split into steps. Domain Omnigent decides how each xMuscle step is carried out, tested and prepared for admission. The team judges the result. |
| [Domain factory model](../../../docs/xfactory-domain-factory-model.md), design rule | "Omnigent decides how approved work is decomposed and executed." | The factory's team plans the steps. Omnigent decides how each one is executed. |
| Roles and authority, domain execution roles | "Each DomainxFactory instantiates the execution lead roles that decompose, implement, verify, integrate, and secure its approved work" | The roles that break down one step of an approved plan, implement, verify, integrate and secure the work |
| Roles and authority, interrupts | A closed list of three classes | Adds a risk of serious harm to a person, as the changed rule defines it |
| The domain factory model, layer model, medical example and overlay list | Give "task decomposition" and "How should the approved work be decomposed?" to Omnigent | Give Omnigent the breakdown inside one step, and the team the steps |
| [Work decomposition contract](../../../docs/feature-decomposition.md) | Requires bounded, traceable work units | Keeps that, and points to the shared plan format |
| [Domain factory checklist](../../../docs/domain-factory-implementation-checklist.md) | "Domain work must be decomposed into bounded slices." | Adds the plan owner, second approver, kinds of action and required checks |

The [role rules](specs/roles-authority-model/spec.md) behind the second and third lines change in
this draft. Each domain factory changes its own documents in its own repository.

## Risks

- **Planning slows small work.** One-step plans, existing task lists and standing policies keep it
  quick. The trial measures the added time.
- **A plan looks complete but is poor.** openXplanner checks the form, not the thinking. The plan
  owner answers for the quality, and a council can review it.
- **A wrong kind of action hides a check.** The gate that applies when the action happens still
  stops it.
- **People stop answering.** Progress checks are combined and limited, and no answer is shown as it
  is.
- **An urgent answer is missed.** It goes to a named person at once, then down a list that ends with
  someone who always answers. The list is tested before any step that could lead to harm. The app is
  not an emergency service.
- **Unclear answers cause too many alerts.** The trial counts them, and the medical owner improves the
  list. The rule stays on the side of asking a person.
- **People trust an estimate too much.** It is marked as an estimate everywhere, shows how uncertain
  it is and goes out of date when the values change.
- **Two factories have no team roles yet.** adXfactory and opsXfactory name a person until they do.

## Order of building

1. Plans with jobs and checks, for one kind of low-risk software goal.
2. The subject and tenant planners, then the domain library, then the choice between plans.
3. Participant steps and progress checks, tried first with test data and no real patients.
4. Requests between factories.
