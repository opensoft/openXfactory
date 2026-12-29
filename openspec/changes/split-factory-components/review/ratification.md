# Factory component layout decision

Status: record
Kind: governance
Recorded: 2026-12-27 UTC

Brett Heap ratified [the component layout](../design.md) for
[openXfactory PR #1395](https://github.com/opensoft/openXfactory/pull/1395)
and approved the specified [Foundry mount](https://github.com/opensoft/openXmuscle/pull/1)
in the working session.

> Ratify the layout and approve the Foundry mount, then proceed through normal review and checks.

## Approved inputs

- Proposal [33253701139825c63922152a14278bcd29e640f1](https://github.com/opensoft/openXfactory/commit/33253701139825c63922152a14278bcd29e640f1), tree `6a8a168cbb8bf8d84e3675eaea353b22948bc8e6`.
- [Six approved packet files](packet.sha256) before the status and review edits. The inventory SHA-256 is `4af1e0b2d318759bd5b31782d3dac6e333f431dbf9db17bc0daa7a916f42cdcd`.
- xMuscle [90d3584b68f7a397310e4aba876369facaa103ac](https://github.com/opensoft/openXmuscle/commit/90d3584b68f7a397310e4aba876369facaa103ac), selecting openXfoundry `819830ec078a9e82966d4430559a3007dcbfc9f0`. Both the [shape check](https://github.com/opensoft/openXmuscle/actions/runs/52157818981) and the [dependency check](https://github.com/opensoft/openXmuscle/actions/runs/52157819264) passed. The [merge](https://github.com/opensoft/openXmuscle/commit/1966e74d72f29ca41fa826ef6619ed3489001781) retains the reviewed tree `3fc51f60afc672ba8693810b7c83938cc17d5b37`.

## Scope and review

The reference stack retains the shared contracts and three direct component
dependencies in the approved design. xMuscle alone selects the Foundry.
This decision covers the layout and the named mount. It leaves independent
reviews, protected-branch checks, parent pin approvals, contract publication,
domain upgrades and live deployment under their existing controls.

Local review found no extra gitlinks in the four selected xMuscle and Foundry
legs. Future legs could introduce another component edge. The parent admission
check must inspect the leaves and reject an extra dependency even when the
leg digest is correct. Include that case in the qualification suite before
adoption. Preserve the naming and orchestration work as separate decisions.

To check the approved inputs from the repository root, run

```sh
set -eu
rev=33253701139825c63922152a14278bcd29e640f1
file=openspec/changes/split-factory-components/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = 6a8a168cbb8bf8d84e3675eaea353b22948bc8e6
test "$(sha256sum "$file" | cut -d' ' -f1)" = 4af1e0b2d318759bd5b31782d3dac6e333f431dbf9db17bc0daa7a916f42cdcd
test "$(wc -l < "$file")" -eq 6
while read -r digest path; do
    test "$(git show "$rev:$path" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$file"
```
