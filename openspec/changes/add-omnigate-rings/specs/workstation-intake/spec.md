## MODIFIED Requirements

### Requirement: Enrollment handoff authority

The workstation-intake product SHALL inspect only authorized non-secret device
facts and show the purpose and authority of the selected route before making a
change. For managed intake it SHALL record owner and tenant authorization and
hand enrollment to supported Microsoft experiences. For personal contribution
it SHALL record owner consent for the specific installation through the
Omnigate participation contract, without requiring or initiating device
management. It MUST NOT present itself as an MDM authority, embed reusable
tenant enrollment authority in a public application package, or switch routes
silently. Device policy and existing management restrictions remain in force.

#### Scenario: Eligible unmanaged workstation is accepted
- **WHEN** device, owner, tenant, platform and handling checks authorize managed intake
- **THEN** the product MUST select and launch the approved Microsoft enrollment route
- **AND** completion MUST remain pending until the owning tenant verifies management and compliance

#### Scenario: A personal computer contributes without management
- **WHEN** the owner selects personal contribution on an eligible computer
- **THEN** the product MUST offer the volunteer route without Microsoft device enrollment
- **AND** it MUST preserve volunteer restrictions even if the owner belongs to a customer organization

#### Scenario: A route is unavailable
- **WHEN** a managed enrollment fails or device policy disallows the requested contribution
- **THEN** the app MUST explain the block and leave that route inactive
- **AND** it MUST NOT fall back to a different route, claim compliance or weaken policy

#### Scenario: Enrollment credential would enter the package
- **WHEN** a build attempts to include a bulk token, Graph application secret, signing private key, or tenant administrator credential
- **THEN** release validation MUST fail
