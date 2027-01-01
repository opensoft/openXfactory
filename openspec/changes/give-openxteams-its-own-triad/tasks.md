# Tasks

## 1. Agree

- [x] 1.1 Have a separate reviewer check the first version. It found 15 problems, and this version answers them.
- [x] 1.2 Decide whether a Forman may settle low-risk disagreements. The owner agreed on 2026-12-29, if they are recorded.
- [x] 1.3 Decide what runs the teams. The owner chose omniXworkers on 2026-12-29, with Hermes profiles built from them.
- [x] 1.4 Have a separate reviewer check the second version. It found ten new problems, and this version answers them.
- [x] 1.5 Decide the order, the standing policy and the deputy. The owner chose them on 2026-12-29.
- [ ] 1.6 Have a separate reviewer check this version.
- [ ] 1.7 Change the worker rules in #1404: omniManager picks the worker, several copies may run, a job matches an exact team and subject, and the spelling is Forman.
- [ ] 1.8 Amend #1392 so that Formen means any two or more.
- [ ] 1.9 Ratify the worker rules and `make-approval-service-replaceable` first, then add both to `sequenced_after`.
- [ ] 1.10 Record the owner's ratification.

## 2. Prepare

- [ ] 2.1 List every place that uses either Hermes program directly, and who owns it.
- [ ] 2.2 Write the role format, and test it with one factory's existing roles.
- [ ] 2.3 Write the first shared role definitions, and name the role that holds each Forman title and any deputy.
- [ ] 2.4 Agree the wiring file's path, format and owner, and add its check to the shared repository shape.
- [ ] 2.5 Write each team's low-risk list, choose where it is kept and get it approved by the owner or the role that the owner names.
- [ ] 2.6 Write the standing policy for team jobs, with its spending cap and end date, for the owner to approve.
- [ ] 2.7 Publish the record format for a Forman's decision, so that the approval service can store and export it.
- [ ] 2.8 Write the shared check for direct use of Hermes, and publish the combined list.

## 3. Try one Forman

- [ ] 3.1 Build one Forman as a Hermes profile from its worker record, with made-up requests.
- [ ] 3.2 Prove that learning is held for review, the scheduler is off, helpers are limited and the sandbox holds.
- [ ] 3.3 Rebuild the profile on another machine and compare its behavior.
- [ ] 3.4 Run the skill and behavior tests for that exact profile. The owner accepts or refuses the result.
- [ ] 3.5 Bring the results to the owner before any team moves.

## 4. Create

- [ ] 4.1 Get the owner's go-ahead to create the three repositories, after 2.2 and 2.3 are done.
- [ ] 4.2 Create them from the shared repository shape, and check a fresh checkout.
- [ ] 4.3 Teach openXmind's checks about the new component.
- [ ] 4.4 Update `scripts/factory_components.py`, `scripts/verify-factory-components.py`, `tests/component_assembly/` and the repository map here. Test a second openXteams selection and a link back to xMind.
- [ ] 4.5 Tell each domain factory that checks the whole chain, and wait for its update before it selects the new version.

## 5. Build

- [ ] 5.1 Build the team operations with a stand-in agent program.
- [ ] 5.2 Build the Hermes Agent adapter.
- [ ] 5.3 Offer the operations as a service, with a health check, a backup and a tested restore.
- [ ] 5.4 Run it beside today's setup and compare the answers.

## 6. Adopt

- [ ] 6.1 Add wiring files to openXmesh, openXmuscle and openXfoundry, and mark what openXteams does not use yet.
- [ ] 6.2 Select openXteams in openXmind, then openXmind in openXfactory.
- [ ] 6.3 Turn on the check that refuses new direct use of Hermes.
- [ ] 6.4 Move the first domain factory when its owner approves, then the others.
