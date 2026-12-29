# Design

## Context

The factory pin controls today's gates. Each candidate needs its own reviewed manifest and dependency lock. A diagnostic must never depend on a developer's global CLI or alter the operator's installation.

## Goals and limits

Read exact Git objects and compare the entire tracked tree. Keep evidence private and outside the repository. Exclude uncommitted edits explicitly. Do not rewrite a packet, infer ratification, grant an exception, invoke a model, publish a release or advance a pin.

## Decisions

Use the existing verified installer and shared validator with process-local selectors. Materialize only regular corpus files into disposable directories. Compare all active archives independently across the original baseline, revised baseline and revised candidate. A changed requirement is a review event even if heuristic risk signals match. Carry an independent review queue alongside objective failures and archive output.

## Risks and rollout

Markdown classification can be incomplete. Preserve whole-file changes for review and block ambiguous identities. Git trees cannot prove consumer-specific workflows or live behavior. Require the native domain tests, governed wrapper and a human decision separately. Roll back by discontinuing the optional diagnostic. No tracked input or governance state needs restoration.
