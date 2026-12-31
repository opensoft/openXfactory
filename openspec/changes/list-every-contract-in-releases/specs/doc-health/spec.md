## MODIFIED Requirements

### Requirement: Release-inventory drift
The release-inventory drift family SHALL compare, for every repository in
scope that declares a contract bundle, each member of that bundle's release
digest inventory against the blob the repository carries at the checked commit,
and report where they differ.

THE COMPARISON SHALL COVER THE RECORDED `git_mode` AS WELL AS THE DIGEST. An
inventory entry records both, and a mode-only change — an executable bit set or
cleared on a validator — leaves the blob bytes and therefore the digest
identical. A family that compared digests alone would report a validator whose
executability had changed as MATCHING, which is the silent-drift class this
whole capability exists to close. The canonical verifier already distinguishes
them (`HGR-RELEASE-DIGEST-MISMATCH` and `HGR-RELEASE-MODE-MISMATCH`); this
family SHALL NOT be weaker than the verifier whose gap it exists to cover.

The obligation being checked belongs to `release-surface-integrity` ("The
declared bundle describes the release surface"), the capability this change
adds; this requirement defines only how doc-health checks it, in the same
by-reference relationship tag hygiene already has with `document-lifecycle`'s
marker grammar.

THE FAMILY SHALL SPLIT ITS FINDINGS IN TWO, because the two states are
different facts and reporting them alike would make the common one hide the
serious one. NON-EDITORIAL drift — any member other than the changelog, the
manifest and the README — SHALL be reported at `error`, because a normative
contract's bytes moved while the repository went on declaring a bundle that
describes different bytes. EDITORIAL drift — those three members and nothing
else — SHALL be reported at `info`, because it is the expected bounded state
between cuts and the next cut re-baselines it. Both verdicts are Brett's ruling
of 2026-08-24: `info` rather than `warning`, so a condition nobody should act on
does not hold a permanent yellow row in every report.

DIGESTS SHALL BE COMPUTED OVER RAW BYTES, never over decoded text. The
inventory's own identity rule is the SHA-256 of raw Git blob bytes and names
text canonicalization as an invalid digest source, so a family that read the
blob as text would compute a different number and report drift that does not
exist on any file whose bytes are not pure ASCII.

THE FAMILY SHALL NOT BE CLASSIFIED `contested`, and the reason is structural
rather than a taste call. Both of its findings are RESOLVED BY A RELEASE CUT,
which is exactly the act that makes them vanish between reports — and a
`contested` finding that vanishes without citing a change or a disposition
against its finding id is re-emitted as an `error` under the uncited-resolution
rule. Classifying this family `contested` would therefore turn every correctly
performed release cut into a new error, which is an enforcement channel
arriving through the back door on precisely the runs that prove the family
working. Severity and resolution class are one later decision, taken together
by ruling.

The family SHALL be reported as skipped, never silently omitted, where a
repository declares no bundle at all, or where version control cannot answer —
an unavailable git dependency, or a commit that does not resolve. THE SKIP IS
RESERVED FOR "THE QUESTION COULD NOT BE ASKED": a declared bundle whose
inventory file is ABSENT is an ANSWER — an invalid release declaration — and is
reported at `error`, exactly as the scenarios below require, and a member absent
at the commit is drift rather than a skip.

**A SECOND CORRECTION, 2026-08-25, SAME DEFECT FAMILY (PR #331, Copilot).** The
sentence above once said the family is SKIPPED where "the declared bundle's
inventory file is absent" — a stale survivor from before the proposal round's
tightening, which decided that case is an `error`. The scenarios below and the
shipped code had said `error` since; only the summary sentence lagged, and
promotion faithfully copied the inconsistency into canon. Corrected so the prose
states what the scenarios decided. THIS CHANGES NO DECISION: the scenarios
govern, the code already implements them, and the sentence is aligned to both
rather than either being altered.

**Modified by `list-every-contract-in-releases`:** the text above is unchanged, and this
paragraph is added. The
family SHALL read the mark that `release-surface-integrity` defines for files that may change between
releases. Changes to marked files, in digest or mode, SHALL be reported as one `info` finding on the
declared inventory's path, which gives their number and names them. Wherever this requirement or a
scenario above says a non-editorial member, or a member other than the three, it SHALL mean one without
the mark. A listed file that is absent SHALL stay an `error`, marked or not. An inventory without marks
SHALL be judged as before.

For a file in another repository, the family SHALL compare the file at the commit that the checked
commit selects. When an entry gives another name, it SHALL compare the file at that name too. If a
repository cannot be read, the family SHALL report a skip that names it and gives the number of files
that were not checked, and SHALL keep the findings for the files that it did compare. When the checked
commit holds an inventory for a later version than the one it declares, the family SHALL report an
`error`.

#### Scenario: A non-editorial member has drifted
- **WHEN** a member other than the changelog, the manifest or the README differs from the digest the declared bundle's inventory records
- **THEN** the family MUST emit an `error` finding naming that member and the declared bundle
- **AND** the action MUST name a release cut through the bundle realization order, never a hand-edit of the inventory

#### Scenario: Only editorial members have drifted
- **WHEN** the only differing members are the changelog, the manifest and the README
- **THEN** the family MUST emit `info` findings only, and the run MUST NOT redden under a gate set to `error` or `critical`

#### Scenario: The tree matches the declared bundle exactly
- **WHEN** every inventory member matches its recorded digest
- **THEN** the family MUST emit no finding

#### Scenario: A repository declares no bundle
- **WHEN** a repository in scope carries no declared contract bundle at all
- **THEN** the family MUST report a skip naming the reason, never an empty pass

#### Scenario: A declared bundle has no inventory
- **WHEN** a repository DECLARES a bundle and that bundle's inventory file is absent
- **THEN** the family MUST emit an `error`, never a skip — a declaration naming an inventory that does not exist is an INVALID RELEASE DECLARATION, not an absent capability, and it is what a mistyped bundle name or a half-created release looks like
- **AND** the canonical verifier already reports this condition as `HGR-RELEASE-INVENTORY-MISSING` rather than declining to answer

#### Scenario: An inventory member is absent at the commit
- **WHEN** a member the declared bundle's inventory names does not exist at the checked commit
- **THEN** the family MUST report it as NON-EDITORIAL DRIFT at `error`, never as a skip — a deleted normative member is the strongest form of the drift this family exists to catch, and a skip would make deletion indistinguishable from unavailability
- **AND** this MUST hold even where the underlying blob read degrades to a null result, so the family MUST distinguish "this path is absent at this commit" from "version control could not be consulted"

#### Scenario: Version control cannot answer at all
- **WHEN** the git dependency is unavailable, or the checked commit itself cannot be resolved
- **THEN** the family MUST report a skip rather than fall back to working-tree bytes, because an uncommitted edit is not drift from the declared bundle
- **AND** the skip MUST NOT be used for any per-member absence, which the scenario above governs

#### Scenario: Only marked files have changed
- **WHEN** the only differing members are marked
- **THEN** the family MUST emit one `info` finding that names them, and the run MUST NOT redden under a gate set to `error` or `critical`

#### Scenario: A marked file is deleted
- **WHEN** a marked member does not exist at the checked commit
- **THEN** the family MUST emit an `error`

#### Scenario: A component repository cannot be read
- **WHEN** the family cannot read a repository that holds listed files
- **THEN** it MUST report a skip that names the repository and the number of files not checked, never an absent member
- **AND** it MUST keep the findings for the members that it compared

#### Scenario: The declared version was not updated
- **WHEN** the checked commit holds an inventory for a later version than the version that it declares
- **THEN** the family MUST emit an `error` that names both versions
