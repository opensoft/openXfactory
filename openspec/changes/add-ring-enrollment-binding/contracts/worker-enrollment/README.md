# Offline enrollment candidate

Use `binding.schema.json` to validate either the [request](request.json)
or the [issued lease](lease.json). The receiver selects the appropriate
definition. The caller cannot send a lease in the request position.
Timestamps are exclusive UTC epoch seconds. Identifiers are opaque ASCII
references. No email addresses, passwords, tokens or machine keys belong
in these records.

The broker authenticates the host separately. An approved principal,
installation, host, policy, approval ID, scope set and authority deadline
are trusted inputs. Personal and managed subjects are disjoint. Each worker
ID occurs once per installation. Renewal may shrink or replace only within
current approvals. A revoke carries no workers. Use the generation as a
fence on every lookup. See the [transaction rules](../../design.md).

This directory stages the worker-enrollment addition for review. It is
excluded from the released inventory until a separately approved release.
