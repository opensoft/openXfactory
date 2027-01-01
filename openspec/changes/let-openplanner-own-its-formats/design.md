# Design: openPlanner's formats

Status: draft

## Decisions

### 1. One named exception

A general rule for "neutral products" would be easy to stretch, because any new part could call itself
neutral. So this change names openPlanner alone. Another product needs its own decision.

### 2. The line between a plan and a factory rule

| openPlanner's formats | Factory contracts |
| --- | --- |
| What a mission, a plan and a task look like | Which kinds of plan need which approval |
| How a responsibility and its state are written down | Which team or role owns it |
| How an estimate is marked | Which checks are required |
| How a connector reads and writes tasks | A job request, an approval, a permit and a record |

openPlanner may well have its own words for "approved" or "owner", because people use it without a
factory. That can't be forbidden from here, and it does no harm as long as no part of the factory
reads them as its own approvals and roles. The rules say so.

### 3. Safe without control

openXfactory gives up the right to approve openPlanner's formats. It keeps the right to decide what
the factory uses. The rules for moved contract families don't fit, because openPlanner's formats never
lived here and have no earlier checker to compare with. So the rules give openPlanner its own short
list: cases, a test, a list of changes and the owner's approval. A profile is a second check, so it can't loosen anything.

### 4. Why not start here and move later

The ratified rules allow a family to move to a component. That would work for a part of the factory,
but openPlanner is meant for people who don't use the factory. Until the move, their product would wait for releases
of this repository.

## Risks

- **The two drift apart.** A profile can be only stricter, and other needs go to openPlanner as proposals.
- **openPlanner goes another way.** The factory stays on its selected version until the owner decides.
- **Two places to look.** Only the part that mounts openPlanner chooses the version, as the
  ratified pin rules require. openXfactory records that version and the exact files that it uses.
