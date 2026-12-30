## ADDED Requirements

### Requirement: A change to the release tool keeps published results

This applies to a pull request that changes the release tools, the release command, the reader that
they use, or `scripts/carved_reach.py`. Before it lands, its author SHALL run `verify-commit` for
every published release at that release's own commit, with the code before and after the change. The
output and the exit code SHALL match. The pull request SHALL record the comparison, with the number
of releases compared. The owner SHALL approve each difference, on the record, before the change
lands.

A file that such a change adds to the release list SHALL count only from the release that first
publishes it. Checking an older release SHALL NOT report that file as missing.

#### Scenario: A new folder joins the release list
- **WHEN** a change adds a folder to the release list and an older release is checked at its own commit
- **THEN** the result is the same as before the change

#### Scenario: An old release starts to fail
- **WHEN** a published release passed before a change to the release tool and fails after it
- **THEN** the change does not land until the cause is fixed or the owner approves the difference
