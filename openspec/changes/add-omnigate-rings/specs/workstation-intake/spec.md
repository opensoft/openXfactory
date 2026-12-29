## MODIFIED Requirements

### Requirement: Enrollment handoff authority

Before starting intake the app SHALL show who controls each available route
and obtain an explicit choice. In this requirement, intake means a request
to enroll the workstation in tenant management.

The workstation-intake product SHALL inspect only authorized non-secret device
facts, record owner and tenant authorization, and hand enrollment to supported
Microsoft experiences. It MUST NOT present itself as an MDM authority or embed
reusable tenant enrollment authority in a public application package.

Personal contribution SHALL be available as a separate choice before intake.
On this route the app MUST inspect only authorized non-secret device facts,
verify owner consent for this installation through Omnigate and respect
existing device policy. It MUST NOT initiate tenant management, switch
routes silently or use personal contribution to avoid a management restriction.

#### Scenario: Eligible unmanaged workstation is accepted
- **WHEN** device, owner, tenant, platform, and handling checks authorize intake
- **THEN** the product MUST select and launch the approved Microsoft enrollment route
- **AND** completion MUST remain pending until the owning tenant verifies management and compliance

#### Scenario: Enrollment credential would enter the package
- **WHEN** a build attempts to include a bulk token, Graph application secret, signing private key, or tenant administrator credential
- **THEN** release validation MUST fail

#### Scenario: A personal computer contributes without management
- **WHEN** the owner selects personal contribution on an eligible computer
- **THEN** the product MUST offer the volunteer route without Microsoft device enrollment
- **AND** it MUST preserve volunteer restrictions even if the owner belongs to a customer organization

#### Scenario: A route is unavailable
- **WHEN** a managed enrollment fails or device policy disallows the requested contribution
- **THEN** the app MUST explain the block and leave that route inactive
- **AND** it MUST NOT fall back to a different route, claim compliance or weaken policy
