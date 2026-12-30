## MODIFIED Requirements

### Requirement: Registering a pin in the consumption register is not a bundle cut unless it moves the release membership
Publishing a consumption pin as a contract member SHALL be treated as an act on
the CONSUMPTION REGISTER — `contracts/manifest.yaml` and `contracts/README.md` —
and SHALL NOT be treated as requiring a contract-bundle cut UNLESS it also
changes the CLOSED MEMBERSHIP of the release digest inventory. The two registers
answer different questions and are computed differently: the consumption
register is hand-written and says WHAT A CONSUMER MAY READ AND ON WHAT TERMS,
while the release digest inventory is machine-derived over a closed membership
and says WHAT A DECLARED BUNDLE CONTAINS.

**THE TEST IS MECHANICAL AND SHALL BE STATED RATHER THAN ASSUMED.** A
registration that leaves the derived release membership UNCHANGED moves only
editorial members, whose movement between cuts `release-surface-integrity`
already declares an expected, bounded state that the next cut re-baselines; such
a registration owes no cut and no tag. A registration that DOES move the derived
membership changes what the declared bundle contains, and SHALL go through the
bundle realization order — allocating the next available version, re-deriving
the inventory, and leaving the tag owed on the person who lands the cut.

**AND THE MEASUREMENT IS THE AUTHOR'S TO TAKE, IN THE CHANGE THAT REGISTERS.** A
packet that registers a pin SHALL record the derived membership before and after
its own diff, so that "no cut is owed" is a measured fact in the record rather
than a claim a later reader has to re-derive. Silence about the membership is
not evidence that it did not move.

**Modified by `list-every-contract-in-releases`:** the text above is unchanged, and this
paragraph is added. From
the first release cut under "A release lists every contract file it offers" in
`release-surface-integrity`, every file under `contracts/` and every registered file is a member of
the next list. Adding or registering a file that will carry the mark for files that may change between
releases SHALL NOT need a cut of its own, and the next cut SHALL list it. The test and the measurement
above SHALL apply to files without that mark.

#### Scenario: A registration moves only the editorial members
- **WHEN** a change registers a pin in `contracts/manifest.yaml` and `contracts/README.md` and the derived release membership is unchanged
- **THEN** no bundle cut and no release tag is owed, the two edited files being editorial members whose movement between cuts is expected
- **AND** the change records the before-and-after membership so the conclusion is measured rather than asserted

#### Scenario: A registration adds a file to the closed release membership
- **WHEN** a registration also makes the registered artifact a member of the derived release digest inventory
- **THEN** the declared bundle's contents have moved and the change goes through the bundle realization order rather than landing as a register edit
- **AND** the tag remains owed on the person who lands the cut, exactly as it is for any other cut

#### Scenario: A packet claims no cut is owed and shows no measurement
- **WHEN** a registering packet asserts that no bundle is spent but records no derived-membership reading
- **THEN** the assertion is unevidenced, because the membership is computed rather than obvious and a reader cannot tell an unmoved membership from an unmeasured one

#### Scenario: A new contract file will carry the mark
- **WHEN** a change adds or registers a file that may change between releases
- **THEN** no bundle cut and no release tag is owed for it, and the next cut lists it

#### Scenario: A new file joins a strict group
- **WHEN** a change adds a file that will be listed without the mark
- **THEN** the derived membership has moved, and the change goes through the bundle realization order
