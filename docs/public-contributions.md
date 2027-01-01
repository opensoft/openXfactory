# Public contributions

Status: draft
Kind: architecture
Repository context: openxFactory
Purpose: describe how a contribution from anyone travels from a fork to a merge, and how
verified contributors will move faster later.

Anyone may fork this repository and contribute. The aim is that ordinary changes need no
routine human step, verified contributors move faster, and changes to the safeguards always
need a person.

This page is the plan. The first step has its own proposed rules in
[accept-public-contributions](../openspec/changes/accept-public-contributions/proposal.md).
Each later step needs its own ratified change. Nothing here is in force yet.

## From fork to merge

1. **Open.** Someone opens a pull request from a fork. Its test runs wait for a release. The
   [proposed rules](../openspec/changes/accept-public-contributions/design.md#7-check-for-a-release-inside-each-workflow-too)
   name one limit, for members of the organization or of this repository.
2. **Screen.** Fixed rules check the size, the contributor's limits and the files changed. No
   contributed code runs.
3. **Review.** Formen, the factory's AI managers, read the change. They find it safe to test,
   ask for changes or refuse it.
4. **Test.** Tests run on that exact commit, in a throwaway environment without keys.
5. **Decide.** Formen look at the change, the results and the discussion.
6. **Merge.** Merge Master checks that every approval matches the exact commit and that the
   change passes with the latest base branch. Then it merges.

A new commit cancels earlier approvals and returns to step 2. Merging does not release or deploy
anything. In the first step, the owner decides every merge.

## Contributor levels

People will be able to prove who they are and sign contributions with their openWallet.

| Level | Who stands behind it | Before testing | Limits | Before merging |
| --- | --- | --- | --- | --- |
| Unknown | Nobody | Full review | Low | Stricter review, with a second independent reviewer |
| 1 | An accredited organization vouches for its staff | Quick safety check | Moderate | Formen decide |
| 2 | A registry for people checked them directly | Quick safety check | Higher | Formen decide |
| 3 | Level 2, plus a live openMFA check that the person is present | Quick safety check | Highest | Formen decide |

- Nobody has to be verified. Unknown contributors are welcome, and their changes take longer.
- A signature covers the repository, the pull request and the exact commit. Without a valid one,
  the pull request follows the unknown path.
- A level says who someone is. It does not say that their code is safe.
- Level 3 is checked when it matters, such as when someone changes their wallet key.
- An AI agent may contribute with its own wallet. Its openAgent record names the ID number of the
  verified person or organization responsible for it.

## What no level skips

- Contributed code is tested without keys and without access to a private network.
- Formen review the change before it merges, and treat everything in it as untrusted.
- Reviewers can't merge, the test system can't approve, and Merge Master can't replace a missing
  approval.
- A person decides on protected changes: workflows, review and merge rules, security, keys, pins,
  contracts, governance and outside dependencies.

## The registry for people

The registry checks people, issues level 2 IDs, lists accredited organizations and withdraws IDs.
It is separate from openAgent, which does this for agents, and uses the same formats and trust
rules. Opensoft will run it at first. An independent body could take over later, so IDs use open
formats and don't depend on Opensoft's own systems.

**Accreditation.** The owner approves each organization at first. An organization must:

- be real and legally registered
- check the identity of its own staff
- report quickly when someone leaves or loses a key
- name a responsible person
- accept that its accreditation can be withdrawn

The list is public. Opensoft follows the same checklist and appears on the same list.

**Privacy.** The registry keeps an ID number, the level, who vouched, the end date, the status and
the public wallet key. It never keeps scans of documents or images of faces. The public sees
"verified contributor", and a real name only if the person chooses. Level 2 needs a legal review
before it opens.

## Order of work

| Step | Result | What it needs |
| --- | --- | --- |
| A | Anyone can contribute. Formen recommend and the owner approves each merge | The proposed rules are ratified |
| B | One low-risk kind of change merges automatically, then others, one at a time | Evidence from step A and a ratified change for each kind |
| C | Level 1 | A public list of accredited organizations, and signing with openWallet |
| D | Level 2 | The registry for people |
| E | Level 3 | A live check for people in openMFA |

## Not decided yet

- the registry's name
- the exact limits for each level, which step A should show
