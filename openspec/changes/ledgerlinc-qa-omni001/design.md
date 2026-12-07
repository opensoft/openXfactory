## Context

The two existing clearing entries and the xFactory consumer pin Brett's artifact runner. Windows 365 confirms that Omni001-XEAON is a dedicated Cloud PC assigned to Omni001@opensoft.one. Its Entra device ID is cf287ce7-7f73-4da7-adfb-c501bd7dd670. The cloud PC name is a display and runtime assertion. The enrollment must also bind the independently verified device identifier.

## Goals / Non-Goals

**Goals:** Run the existing Portfolio operations under the confirmed Omni001 QA account on the assigned managed Cloud PC. Require browser readiness before sending exactly one synthetic invoice and publish the existing independent receipt.

**Non-Goals:** Additional Cloud PCs, a second Portfolio caller, community execution for private LedgerLinc QA, tenant sign-in policy changes, credentials in the job payload, and changes to other projects' runner selection.

## Decisions

- Update the two clearing entries in an exact reviewed release. Use the verified Omni001 OmniWorker artifact runner in xfactory-ledgerlinc-qa-browser-workers. Restrict that group to the clearing workflow on xFactory main. The shared artifact group also runs council jobs without a host label.
- Bind the consumer's managed host, approved Windows account, Edge profile, and installed digest to the same device enrollment. Keep the approved origins, company identifiers and fixture unchanged.
- Verify the interactive desktop, private DNS and trusted HTTPS, and both application sessions, then open and hash the existing synthetic PDF. A session that needs human attention remains unavailable for dispatch.
- Verify one open unposted Client 01 draft, the linked original PDF hash, and zero matches in Client 02. Keep the hosted independent receipt check.

## Risks / Trade-offs

- The published contract and installed browser runtime must move together. The previous binding stays available for rollback.
- Windows and Edge sharing an identity simplifies SSO. Entra can still request reauthentication.
