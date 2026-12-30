## Context

**Formen** are the factory's AI managers. For code, the
[ratified review lane](../add-substantive-review-lane/specs/roles-authority-model/spec.md)
says which of them review: codexFactory's councils. This change uses those reviewers and adds
what is special about a pull request from a stranger.

### What happens today

This comes from reading the workflows on 2026-12-29. No fork pull request has been tried.

| Part | Behavior for a pull request from a fork |
| --- | --- |
| Test runs | GitHub can hold them until someone with write access approves. A repository setting says for whom. [GitHub's strictest choice](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#controlling-changes-from-forks-to-workflows-in-public-repositories) still exempts members of the organization and of the repository. |
| Stored keys | GitHub does not pass them to the run. |
| `pytest-suite`, a required check | One step reads a private repository with a stored key. Without the key its tests are skipped. The check pins the exact number of skipped tests, so it is expected to fail. |
| `merge-master-approval` | Uses `pull_request_target`, which GitHub runs without a hold. It reads its rules from the base branch and never runs the pull request's code. |
| Code-owner review | Required for workflows, pins and the merge rules. |

## Goals / Non-Goals

**Goals:** let anyone contribute, run no unreviewed code, keep keys away from outside code and
collect evidence about the reviews.

**Non-goals:** automatic merging, contributor identity, and new machines for testing.

## One contribution

```mermaid
flowchart TD
    accTitle: An outside contribution in this first step
    accDescr: A pull request is screened by fixed rules and read by Formen. Protected changes also go to a person before testing. Approved commits are tested without keys. Formen recommend, and the owner decides whether to merge. A new commit returns to screening.
    A[Pull request from a fork] --> B[Screen: fixed rules, no code runs]
    B --> C[Formen read the change]
    C -->|Changes needed| A
    C -->|Refused| X[Closed with a reason]
    C -->|Safe to test| P{Protected change?}
    P -->|Yes| H[A person looks first]
    P -->|No| D[Tests on that exact commit]
    H --> D
    D --> E[Formen recommend]
    E --> F{Owner decides}
    F -->|Yes| M[Merge]
    F -->|No| A
```

## Decisions

### 1. Review before testing

Tests run the contributor's code, so a harmful pull request acts when it is tested, not when
it is merged. Reading comes first. A review can still miss hidden harm, so the test
environment also has no keys and is thrown away afterwards.

### 2. Tie every approval to one commit

Otherwise someone could get a harmless commit approved and then push a harmful one.

### 3. Treat the pull request as evidence, never as instructions

Code, comments, commit messages and file names can all contain text meant to steer an AI
reviewer. Reviewers therefore hold no keys, run no contributed code and return only a verdict.
A verdict cannot merge anything.

### 4. Split a check that needs a key

Running the whole check with a key would hand the key to outside code. Ignoring its failure
would weaken it for everyone. Instead, the part that needs a key runs separately, from the base
branch, and reads the contribution only as data. The remaining part runs without a key.

### 5. Look at protected changes before testing too

A pull request brings its own copy of the workflow files, so it can change what the test run
does. A person therefore looks before the run, not only before the merge.

### 6. Release tests by hand at first

Someone with write access presses GitHub's approve button after the Formen review. An automatic
release needs an identity that can start tests but cannot merge, change rules or read keys. That
identity does not exist yet, and it can come later without changing these rules.

### 7. Check for a release inside each workflow too

GitHub's hold depends on who opened the pull request. It does not hold members of the
organization or of the repository, even when they contribute from a personal fork. So every
workflow that runs contributed code first looks for a release of that exact commit, and stops if
there is none. It stops with a failure, because GitHub counts a skipped required job as passed.

**This check has a limit.** An ordinary pull request run uses the contributor's own copy of the
workflow, so an exempt person can remove the check. Three things contain that case:

- the run has no stored keys and cannot reach the organization's machines
- its results do not count, and the pull request goes to a person
- it can only come from someone the organization has already admitted

The owner accepts this limit in writing before outside contributions open, or asks for a control
that removes it.

### 8. Keep the owner's yes for every merge

The review lane allows automatic approval only for narrow kinds of change to documents and
generated files. Ordinary code is outside that limit today. Widening it needs an amendment to
the lane's floor, supported by the evidence this step records.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| Test first, review what passes | Runs unknown code before anyone has read it. |
| Trust someone after one merged change | One harmless change is an easy price for unreviewed runs. |
| Accept contributions only from verified people | There is no way to verify them yet, and it turns away casual contributors. |
| Rely on GitHub's setting alone | It exempts members who contribute from a fork. |
| Leave exempt people out of these rules | Their unreviewed code would run by design, not only when someone removes a check. |
| Copy each contribution to an internal branch and test it there | Runs outside code with the repository's keys. |

## Stages

1. The owner ratifies this change.
2. Make each required check passable without a stored key.
3. Add the release check to the workflows, turn on GitHub's strictest hold and publish
   `CONTRIBUTING.md`.
4. Rehearse with harmless and deliberately bad pull requests from the forks of two test accounts:
   one that GitHub holds and one that it exempts.
5. Accept real contributions, with the owner approving each merge.
6. Review the evidence before proposing any automatic merge.

To go back, stop releasing test runs. Pull requests then wait. The limit in decision 7 still
applies to exempt people.

## Risks / Trade-offs

- **The owner becomes the bottleneck.** That is the price of the evidence. Fixed limits on size
  and number keep the queue manageable.
- **An exempt person can remove the release check.** Decision 7 says what contains that case.
- **Reviewers can be fooled.** No keys, a throwaway test machine and the owner's decision limit
  the harm.
- **Many low-quality pull requests.** Screening closes the obvious ones before a review is spent.
- **Splitting a check could weaken it.** Each split must show that the same tests still run.

## Open Questions

- What size and number limits should screening start with? The rehearsal should suggest them.
- How much evidence is enough to propose the first automatic merge?
