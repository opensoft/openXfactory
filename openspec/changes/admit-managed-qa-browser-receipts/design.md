# Design

## Context

The canonical browser acceptance receipt currently recognizes manual sign-in. The receipt retains correlations for the worker, approval, fixture, and evidence that the browser observed.

## Decisions

- Add the managed-sso value to sign_in. Under this mode the receipt requires client_control, recording the configured control company identifier and a zero matched count.
- The deployment finalizer obtains the control count independently and checks the approved workload selected managed sign-in. The browser supplies its own draft and original PDF observations.
- Manual receipts keep their previous schema shape. Publish the additive contract in the next serialized bundle release before the assembly advances its pin.
