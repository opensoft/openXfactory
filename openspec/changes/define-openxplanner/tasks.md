# Tasks

## 1. Agree

- [x] 1.1 Decide who writes a plan. The owner chose the factory's own team on 2026-12-30.
- [x] 1.2 Have a separate reviewer check the first version. It found 14 problems, and this version answers them.
- [x] 1.3 Decide what each layer's planner holds. The owner chose the three planners on 2026-12-30.
- [x] 1.4 Have a separate reviewer check the second version. It found five blocking problems and ten smaller ones, and this version answers them.
- [x] 1.5 Settle the five safety answers. The owner accepted the suggested ones on 2026-12-30.
- [x] 1.6 Have a separate reviewer check the third version. It found three blocking problems and 14 smaller ones, and this version answers them.
- [x] 1.7 Have a separate reviewer check those last changes, and the rules for planning tools, waiting and failed starts. It found two blocking problems and several smaller ones, and this version answers them.
- [x] 1.8 Decide where a plan's steps run. The owner agreed on 2026-12-30 that the team judges and xMuscle does the work.
- [x] 1.9 Have a separate reviewer check that rule and the latest fixes. It found nothing that blocks, and this version answers its smaller points.
- [x] 1.10 Decide whether a goal can have several possible plans. The owner asked for this on 2026-12-30.
- [x] 1.11 Have a separate reviewer check the rules for choosing between plans. It found four blocking problems, and three more in the fixes. A check of the last edits found nothing that blocks. This version answers all of them.
- [x] 1.12 Decide whether an archived plan can come back. The owner chose yes on 2026-12-30, after the same new checks.
- [ ] 1.13 Have the owner read it, including the split of standing orders between domain and clinic.
- [ ] 1.14 Settle the order with the drafts that this depends on, then add each to `sequenced_after` once it is on `main`.
- [x] 1.15 Add this change to the README's OpenSpec records and to the ordering ledger when its pull request opens.
- [ ] 1.16 Record the owner's ratification.

## 2. Prepare

- [ ] 2.1 Change the wording of the documents that the design lists.
- [ ] 2.2 Write the shared formats for a goal, a plan and a list of required checks, with good and bad examples. Test them with one software plan and one that is not about software.
- [ ] 2.3 Write their checker, and release them under the contract versioning policy.
- [ ] 2.4 Ask each domain factory for its plan owners, deputies, response times, second approver, kinds of goal, kinds of action, required checks and what a team step may do.
- [ ] 2.5 Agree the operations between openXteams, openXplanner, the approval service and omniXgate.
- [ ] 2.6 Write a first standing policy for one kind of low-risk goal, for the owner to approve.

## 3. Build the first part

- [ ] 3.1 Move openXmind's review planning code under openXcouncil's name, in its own change there.
- [ ] 3.2 Build the openXplanner package for jobs and checks, with stand-ins for approval, records and jobs.
- [ ] 3.3 Test every refusal, a crash before and after sending, a withdrawn goal, a new rule, two versions at once, a replaced running step, an ended consent, an action whose outcome is unknown and a step that keeps failing to start.
- [ ] 3.4 Run one real codeXfactory goal with the package watching and releasing nothing. Compare its order with what the team did.
- [ ] 3.5 Measure the time that planning adds, and bring the results to the owner.
- [ ] 3.6 Let it release steps for one low-risk kind of goal, after the owner approves.
- [ ] 3.7 Build an adapter for drafts from Hermes Agent, and prove that the tool cannot start a job. A plan owner may write plans without it.

## 4. Add the planners and participants

- [ ] 4.1 Build the subject and tenant planners, and test that a filter never shows more than the viewer may see.
- [ ] 4.2 Build the domain library, with adoption by a tenant and withdrawal for safety.
- [ ] 4.3 Build the choice between plans with made-up estimates. Test a refused choice, an outdated estimate, a plan set aside under an old rule, an archived plan that comes back, a plan archived for safety and a switch while a job is still open.
- [ ] 4.4 Build participant steps and progress checks with a stand-in app and test data.
- [ ] 4.5 Have medXfactory name the kinds of goal where a clinician checks plans before a patient sees them, and write its lists of urgent answers, of steps that are unsafe to stop, of steps that could lead to harm and of steps that need consent, and how often a clinic tests its list. A clinician approves them.
- [ ] 4.6 Have medXfactory declare its emergency workflow under the memory gateway's rules.
- [ ] 4.7 Have the first clinic name who receives urgent answers, and test that list at every hour that it covers.
- [ ] 4.8 Connect HealthLinc, openChart, openPractice and openHealthHub, each through its own change.
- [ ] 4.9 Try one made-up patient's plan from start to finish, with a changed dose, a stuck refill, withdrawn consent, a refused step, an unclear answer and nobody answering. Real patients need a separate approval, and a clinician's.
- [ ] 4.10 Add requests between factories.

## 5. Adopt

- [ ] 5.1 Select the package in openXmind, then in openXfactory.
- [ ] 5.2 Move the other factories when their owners approve.
