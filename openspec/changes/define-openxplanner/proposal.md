---
Status: draft
Authored: 2026-12-30
Kind: governance
code_surface: openxFactory
target_release: implemented (staged assembly consumption after review)
sequenced_after: [split-factory-components, move-contracts-to-components]
---

# Define openXplanner

## Why

openXplanner is the planning part of xMind, but nothing says what it does. The shared
[workflow contract](../../../docs/workflow-contract.md) already has a stage between an approved
goal and approved work, called "decomposed". No shared part covers that stage, and there is no
shared format for a plan.

The rules also leave open who does the planning. [Roles and
authority](../../../docs/roles-and-authority.md) gives it to Omnigent, on the side that does the
work. The owner decided on December 30, 2026 that a factory's own team writes its plans.

Many plans also need people outside the team. A patient takes a medicine, a project owner tries a
release, and a user restarts a laptop. Nothing says how a plan asks them, or how the team learns
how it is going.

## What Changes

- **Define openXplanner** as the part of xMind that holds, checks and releases plans. It uses no
  AI model.
- **The factory's own team writes each plan.** Each factory names who answers for a plan.
- **Draw the line at the job.** The team plans across jobs. A worker plans inside its own job.
- **Give each layer its own planner.** The owner chose these on December 30, 2026.
  - The **subject** planner holds plans for one subject, with a filter up to all subjects.
  - The **tenant** planner holds the organization's own admin plans.
  - The **domain** planner holds templates, protocols and model standing orders.
- **Let people take part.** A **participant** acts for the subject. Their steps are requests that
  they can decline, and the team checks progress through the factory's app.
- **Let people compare plans.** A goal can have several possible plans, with estimates to help choose.
  One is chosen, approved and run. The others are set aside or archived.
- **Protect people from harm.** An urgent answer reaches a named person at once. Withdrawn consent
  stops the work that needs it. A step that is dangerous to stop goes to an accountable person first.
- **Set one shared plan format.** A factory can add its own fields.
- **Keep judgement with the team, and send finished work to xMuscle.** Each job step carries that mark,
  and nobody checks their own work.
- **Let planning tools draft, and nothing more.** A tool such as Hermes Agent can write a draft. It
  cannot start work, so it stays replaceable.
- **Show why a step is waiting,** and stop trying one that keeps failing to start.
- **Protect the required checks.** openXplanner adds every check that a rule requires, and nobody
  can remove one.
- **Keep people out of routine work.** A standing policy can approve the goal, the plan, its jobs
  and the result.

## Capabilities

### New Capabilities

- [`work-planning`](specs/work-planning/spec.md) sets who writes a plan, what it holds, how it is
  checked and approved, and how its steps are released, changed and finished.
- [`plan-choice`](specs/plan-choice/spec.md) sets how several possible plans for one goal are
  estimated, compared, chosen, set aside, archived and switched.
- [`plan-participation`](specs/plan-participation/spec.md) sets the three planners, who can see what,
  and how participants do their steps and report progress.

### Modified Capabilities

- [`roles-authority-model`](specs/roles-authority-model/spec.md) gains the rule that the team plans
  across jobs, and its rule for execution roles now covers the breakdown of one step only. Its closed
  list of reasons to interrupt a person gains one: a risk of serious harm to a person.

## Impact

- **openXfactory** gains the shared formats and their checker. The
  [design](design.md#text-that-changes) lists the documents whose wording changes.
- **openXmind** gains the openXplanner package. Its present `planner.py` chooses reviewers for a
  council, so it moves under openXcouncil's name in a separate change there.
- **codeXfactory** brings its own plan format in line with the shared one. A small change that
  already has its own task list needs no separate plan.
- **Every domain factory** names its plan owners, their deputies and a second approver, and publishes
  its kinds of goal, kinds of action, required checks and what a team step may do. Before it uses participant steps, it also
  names its app, its urgent answers and the steps that are unsafe to stop. Before
  people compare plans, it names the kinds of goal where a wrong choice could harm someone.
- **Every tenant** keeps the list of people who receive urgent answers, and tests it before it starts
  a step that could lead to harm.
- **medXfactory** splits standing orders in two: a model in the domain library, and the version
  that each clinic's medical director approves.

### Drafts this depends on

These are not on `main` yet, so `sequenced_after` cannot name them. It gains them when they land.

| Draft | What this needs from it |
| --- | --- |
| [openXteams](https://github.com/opensoft/openXfactory/pull/1422) | Tracking of each request, and the standing policy for team jobs. That policy needs to cover plans, their jobs and their results too. |
| `make-approval-service-replaceable`, on the branch `spec/xmind-adapters` | The approval operations and the records |
| [Foundry and worker rules](https://github.com/opensoft/openXfactory/pull/1404) | How a job is submitted, repeated, cancelled and closed |
| [Names for the parts](https://github.com/opensoft/openXfactory/pull/1420) | The names, which are not agreed yet, including openXbridge |

This change creates no repository, moves no file and changes no running service. The
[design](design.md) explains the choices, and the [tasks](tasks.md) list the steps.
