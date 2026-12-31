# How the checks for a contract move work

## Context

Measured on 2026-12-31 with the tools of `separate-shared-contract-tools`, which are built in
[PR #1430](https://github.com/opensoft/openXfactory/pull/1430) but not merged. Each family's checkers
ran in a separate folder with only the family's files. Every example file was deleted once and blanked
once. *Blanked* means that only its comments and an empty record `{}` were left. The families are
described in the [destination map](../../../specs/055-shared-file-finder/destination-map.md).

| Family | Example files | Deleted, still passes | Blanked, checkers do not notice |
| --- | --- | --- | --- |
| Memory gateway | 23 | 0 | 11 |
| Learning records | 64 | 55 | 8 |
| Omnigent contracts | 19 | 17 | 2 |
| Avatar | 42 | 28 | 0 |
| Intent checks | 17 | 4 | 0 |
| Review councils | 351 | 0 | 0 |
| Hermes contracts | 139 | 24 | 110 |
| **Total** | **655** | **128** | **131** |

- **The Hermes runtime command does not judge its examples.** It checks their index. Its Python tests
  judge 101 of the 110 indexed cases. One more needs a database. No command or test that ran reads the
  other eight, which are about overlays and assemblies.
- **The memory gateway mostly describes its cases.** Its checker runs six of the 57 and passes two on
  to other files. It only checks that the other 49 are listed.
- **An empty file says even less.** The learning record checkers skip empty files without a word. They
  noticed 32 of 64 emptied examples, and 56 of 64 blanked ones.
- **Another 15 blanked files are not a gap.** They belong to refused examples in three families, which
  are still refused for the stated reason.

Today's component check, `scripts/verify-factory-components.py`, compares commits, digests and
submodules. It is not a required check. It knows nothing about contract families.

## Goals / Non-Goals

Say how openXfactory decides that a moved family is complete, unchanged and not weaker. This change
moves nothing, builds nothing and does not change who approves.

## Decisions

### Keep everything about a family in one folder

```text
tests/moved_families/<family>/
  files.yaml        what moves, stays, is shared or only mentions the family, and the state of the move
  cases.yaml        the minimum list, and the examples that are not judged
  judge.py          gives cases to the checker and reads the answers
tests/moved_families/selections/<component>/
  <commit>.yaml     one record for each selected version
scripts/moved_families/   the code that all families share
```

The code owners file names both folders. The ring rules keep their own
[minimum list](../../../tests/omnigate_releases/README.md), as the approved rules say.

The move of openDox used the same idea: one row for each file, and a file without a row is refused. Its
tools are written for that one move, so this change takes over the idea and not the code. The shared
reader from `separate-shared-contract-tools` reads files at an exact commit.

### Let the state of the move decide which checks apply

| State | Home | In the sources file | Marked as relocating | Copies must be |
| --- | --- | --- | --- | --- |
| Proposed | openXfactory | No | No | The source with the listed restatements |
| Landed | Component | Yes | Yes | Old contracts and examples the same as the new ones |
| Finished | Component | Yes | No | Only in the component |
| Reversed | openXfactory | No | No | Everything from the last selected version, and only here |

The check refuses a state that does not fit the other files. So nobody can switch the checks off by
taking a family out of one of them.

### Find forgotten files by folder first

A text search alone is not enough, because most examples never name their family. In a trial, each of
the 1,095 files of the seven families was left off its list once:

| Found by | Files |
| --- | --- |
| Its folder | 1,034 |
| Its name, an import or a mention | 54 |
| Neither | 7 |

The seven are five specs, one schema and one database script, all in shared folders. Their names say
nothing about the family. That is why the check prints the specs and contract files that it did not
find. There are 67 specs and about 65 files in shared contract folders, so a person can read that list
for each move.

The search by name also finds files that only mention the family. Their number is workable. These counts
leave out change history, feature records, published release lists and generated reports, because one
row for each folder covers them.

| Family | Other files that name it |
| --- | --- |
| Intent checks | 8 |
| Review councils | 10 |
| Omnigent contracts | 15 |
| Memory gateway | 23 |
| Learning records | 23 |
| Hermes contracts | 33 |
| Avatar | 102 |

These searches run only when the file list changes. If they ran in every pull request, a document that
mentions the memory gateway could block somebody who has nothing to do with the move.

```yaml
state: proposed
files:
  - path: scripts/validate-memory-gateway.py
    moves_to: {repository: opensoft/openXmesh-code, path: scripts/validate-memory-gateway.py}
    source: {commit: <40 characters>, digest: sha256:<64 characters>, mode: "100755"}
    restatements:
      - old: 'ROOT = Path(__file__).resolve().parents[1]'
        new: 'ROOT = find_spec_folder()'
  - path: scripts/test-semantic-context.py
    stays: It tests the ontology, which stays in openXfactory.
  - path: openspec/changes/
    only_names: Change history stays with the repository that decided it.
```

### Ask the checker a question it cannot answer by rote

Most refused examples state their own expected reason in the first line, and the checker compares that
with what it finds. If the judge trusted that line, a component could change both. So the judge
replaces it with a reason that does not exist. The checker then reports the real reason:

```text
FAIL …/dispatch-causeless-fallback/record.yaml: negative failed, but not for its intended reason
'no-such-reason-0000'; got: fallback-cause: an AI-path record for a family with a matched …
```

This was tried without changing any checker:

- All 91 refused examples that state a reason, in five families, gave their real one. In four of the
  families, one run answers for every example. The Hermes overlay checker stops at the first one, so it
  needs a run for each.
- All 350 council cases gave the answer that their index expects, in one run of about a second.
- One checker was changed in a copy to skip a single refused example. Its own test still reported ten
  refused examples and passed. From outside, the answer for that example was missing.

Each family needs its own small judge, because the examples have different forms:

| Family | How the judge gets an answer |
| --- | --- |
| Learning records, Omnigent, intent checks, avatar profile, Hermes overlay | Replace the stated reason |
| Review councils | Replace the expected result in a copy of each case, and give the copies to the checker's `check` command |
| Hermes runtime | Call the function that the tests use for that kind of record |
| Memory gateway | Call the checker's own function for the six refused packets. Give the checker a damaged copy of each accepted example. |

For an accepted case the judge also gives the checker a damaged copy, for example without a required
field. If the checker accepts that too, it only opens the file and does not check it. Reasons are
compared as text, without folder names and other values that change on every run. Where a checker gives
a code for a reason, the list holds the code, so a better wording needs no approval.

Two of the 57 memory gateway fixtures are run by ontology checks that stay in openXfactory. The list
names those checks, and the component's checker is not asked about them.

A run of one family's checkers takes between 0.4 and 5 seconds. One run for each of the 655 files would
take more than 15 minutes on one processor, and the existing job may take ten. So cases share runs, or the
runs go side by side.

### Record what changed, and flag what may be weaker

```yaml
component: components/openXmesh
files:
  - path: spec/contracts/memory-gateway/provider-binding.schema.yaml
    before: sha256:…
    after: sha256:…
    decision: {result: approved, by: <owner>, on: 2027-02-01, record: <link>}
  - path: code/scripts/validate-memory-gateway.py
    before: sha256:…
    after: sha256:…
    no_approval_needed: Only the wording of one message changed.
```

The check reads both versions from the component pins, so an author cannot start the comparison at a
later commit. It prints the rows that it expects, and the author copies them and adds the reasons.

A component could move a rule into a new helper file. So the judge notes every file that the checker
opens. A trial with Python's audit events showed the imported helpers of five checkers without changing
them. Python's saved compiled code has to be off, or it hides the source.

The check cannot understand a rule. It flags every change that could make one weaker and leaves the
decision to the owner. It compares requirements by name and by line. In a schema it ignores only text
that explains. A new optional field is flagged too, because the approved rules count it as accepting an
input that was refused before.

The judge also asks the checker that was selected before. That one refuses a new entry in a closed list,
because it does not know it yet. The difference is a flag for the owner, not a failed case. The new
checker, and the old one that openXfactory still keeps, have to pass every case.

To estimate the work, the changes on `main` since 2026-07-01 were counted, without tests, examples and
README files. Of 100 that touched a contract, a spec or a checker of these families, 40 changed an
existing contract file or removed or changed a line of a spec. The count includes changes that only
touch explaining text, so the real number is a little lower.

A decision belongs to the exact content before and after. If the component edits the file again, the
owner decides again. If only the commit changes, the decision still counts. The approval of a move
covers its listed restatements in the same way, so the first selection does not ask twice.

The check can prove that a decision is recorded. It cannot prove who wrote it. The owner's review of
the folder does that.

### Make the check required before the first move

`Factory component assemblies` already runs for every pull request. It can also be started by hand on
the branch that holds the release commit, which the release needs. It becomes a required check before
the first move lands. Component code runs there only after its commit and digest have been verified,
with a token that can only read.

## Risks / Trade-offs

- **A flag is not proof.** A checker can become weaker in a way that no case shows. Then only the
  author's reason and the owner's review can catch it. The flag for requirements and contracts helps,
  because a rule is normally written there too.
- **A checker could hide what it opens.** One that starts another program can escape the note of opened
  files. Every file in the family's folders needs a row anyway, and the cases still need answers.
- **The judges are new code that must be right.** Each is tested against a checker that accepts
  everything, one that refuses everything and one that skips a case.
- **Judges depend on the checkers.** A judge that calls a function breaks when the component renames it.
  It then fails and never passes by mistake.
- **More work for the owner.** Every new optional field needs a decision. The approved rules already
  chose that.
- **Lists that need upkeep.** The avatar family needs about 100 rows for files that only mention it.
  One row for each folder shortens that.

## Alternatives

- **Let the component's own tests decide.** This needs no judge. But the component can edit those tests,
  and the measurements show that they do not notice a missing example.
- **Change every checker to print one line for each case.** The result would be easier to read. It
  would change every family before it moves, and the component could still edit the output.
- **Rely on a text search.** This was the first draft. It misses most examples, as the trial shows.
- **Search for forgotten files in every pull request.** Nothing would be missed for a day. It would
  stop people who only mention a family.
- **Treat untested examples in another way.** See the
  [owner's decision](proposal.md#decided-by-the-owner).
