# PEM&CO Agent Lab

Public-safe tools and experiments for reliable AI-assisted operations.

## What this lab focuses on

- small-business automation
- agent reliability and receipts
- API / integration diagnostics
- data reconciliation and operational reporting
- Telegram and workflow tooling

## Principles

1. No secret material or client data in public examples.
2. Verify outcomes instead of trusting a successful-looking response.
3. Treat retries on writes as dangerous unless the operation is idempotent.
4. Prefer small, auditable tools with clear inputs and outputs.
5. Separate experiments from production systems.

## First utilities

### `tools/log_signal_scan.py`
A dependency-free Python utility that summarizes recurring error/warning signatures in a text log. It is intentionally generic and does not contain PEM&CO production rules or customer data.

### `tools/write_receipt.py`
A tiny helper demonstrating the receipt/idempotency pattern used before consequential writes.

## Status

This repository is being prepared as a public technical portfolio for PEM&CO. Production code, credentials and private business logic are intentionally excluded.

### `demos/lead-followup/`
A deterministic lead follow-up queue demo. It shows the commercial problem before adding messaging or CRM integrations: who needs follow-up, why, and what the next action should be.
