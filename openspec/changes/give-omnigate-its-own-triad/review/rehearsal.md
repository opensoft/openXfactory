# Local rehearsal of the omniGate Triad

Status: draft

On December 29, 2026 the layout was tried in throwaway local folders. No GitHub repository
was created, and nothing from the rehearsal is kept or used.

## Inputs

| Input | Revision |
| --- | --- |
| Triad generator, [openRepoShape](https://github.com/opensoft/openRepoShape) | `472b3914883bd11bbff3a3ff3efa3125e36191e8`, the one the other components used |
| [openXfoundry](https://github.com/opensoft/openXfoundry) | `d2c8c89a`, the head of `main` |
| [openXmuscle](https://github.com/opensoft/openXmuscle) | `1c741a06`, the head of `main` |

## What was done

1. Generated `omniGate`, `omniGate-spec` and `omniGate-code` as public Triad repositories,
   with local folders standing in for GitHub.
2. Mounted omniGate at `components/omniGate` in a copy of openXfoundry. Added
   `contracts/omnigate-pin.yaml` and the entry in `neutral_product_pins`.
3. Selected that copy of openXfoundry in a copy of openXmuscle, with a matching pin.

## Results

| Where | Check | Result |
| --- | --- | --- |
| omniGate | Manifest, pins and copied files | Passed |
| omniGate | Naming | Passed. The three names read as assembly, spec and code |
| openXfoundry | Manifest | Passed |
| openXfoundry | Pins, with `--pin-source omniGate=components/omniGate` | Passed. The digest was recomputed |
| openXfoundry | Naming | Passed |
| openXmuscle | `scripts/validate-foundry.py` | Refused with "Unexpected Foundry assembly or dependency" |

The refusal is correct today, because openXmuscle allows no component inside the Foundry.

## Not covered

- openXfactory's own component check was read, not run. It also allows no component inside
  the Foundry.
- The generated repositories held no ring rules, so moving the code was not tried.
- Fresh checkouts from GitHub and the GitHub checks were not tried.
