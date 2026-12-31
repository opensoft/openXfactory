# What a release of omniGate has to pass

The [minimum list](minimum-list.json) names the test cases that a release of
[omniGate](https://github.com/opensoft/omniGate) has to pass before anyone may select it. It is
kept here and not in omniGate, so that a release
[cannot lower its own bar](../../openspec/changes/give-omnigate-its-own-triad/specs/factory-component-assembly/spec.md#requirement-a-release-cannot-lower-its-own-bar).

## What is on the list

| Group | Applies to | Contract version | Cases |
| --- | --- | --- | --- |
| `ring-rules` | Every release | `candidate.1` | All 90 [shared examples](../../scripts/omnigate_rings/data/cases) of the 40 [families](../../scripts/omnigate_rings/data/coverage.json) |

Each case has the SHA-256 digest of its input file and of its expected decision. A release that
keeps the name of a case and changes what it tests therefore does not pass.

The cases for omniGate as a service are not on the list yet. They come before the first release
that offers the service.

## When a release passes

Take the list from the newest `main` here, never a copy inside the release. Compare it with the
result of the release's test kit. The release passes only if all of this is true:

- Every group that applies to it is there. A group for "every release that offers the service"
  applies as soon as the release can start as one.
- Every case of those groups is there, with both digests as on this list.
- Each of these cases passed.

A release may have more cases than the list. It does not pass if this list has no group for the
contract version that it uses.

## Change the list

A change needs a reviewed pull request that says why. When an example is added or changed, change
its row in the same pull request. The [check](test_minimum_list.py) names each row that differs
from the examples.

After a change, an earlier pass no longer counts. The selected release has to be tested against the
new list.
