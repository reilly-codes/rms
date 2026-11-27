# RMS spec: overview (start here)
Rent-collection and property-management backend for landlords in Kenya.
One backend (REST API) serves several frontends (web SPA now, mobile later).

## How to use these specs
- Read THIS file, then ONLY the spec file for your task.
- A rule here is decided. A line starting `OPEN:` is pending (see docs/pending.md). Do not build it, do not guess: skip it and list it under PENDING in your reply.
- Spec beats existing code. Known differences: 12-codebase-gaps.md.

## Files
- 01-auth.md: login, tokens, password links, archive
- 02-roles-permissions.md: roles, agencies, who can do what
- 03-properties-units.md: properties, settings, units
- 04-tenants-tenancies.md: tenants, tenancies, deposit, move-out
- 05-invoices.md: billing, invoice types, lines, numbers, water
- 06-receipts-ledger-credit.md: receipts, ledger, credit, deposit
- 07-reconciliation.md: bank statements and matching
- 08-maintenance.md: maintenance requests
- 09-notifications-reports-logs.md: notices, reports, audit log
- 10-quality.md: tests, docs, KISS, security, files
- 12-codebase-gaps.md: code vs spec, with decisions
- 13-data-models.md: every table, field and index
- ../pending.md: everything still open

## Stack and basics
- Python, FastAPI, PostgreSQL (existing code also uses SQLModel and Alembic).
- One repo, one backend, one database for all landlords.
- Every record belongs to one landlord. Every query filters by landlord first, then by property.
- REST APIs documented with OpenAPI.
- Currency KES. Timezone Africa/Nairobi. Money = integer cents, never float.
- Nothing is deleted. Records are archived. No hard deletes anywhere.
- Subscription, M-Pesa STK push and expenses code is removed. M-Pesa stays only as a payment method on receipts.

## Out of scope for now
Online payments (the system only records payments; M-Pesa quick pay later), subscriptions, M-Pesa STK push, a separate expenses module, WhatsApp and SMS, online tenant applications, 2FA, late fees, mobile app, reports across landlords.

## Glossary
- Landlord: owns properties. Property: building/estate, one landlord.
- Unit (house): rentable place in a property.
- Agency: company of property managers (PMs). Agency admin: the PM who manages the agency's accounts.
- Tenancy: tenant + unit + period. Each tenancy has its own ledger and credit.
- Invoice: bill for one unit. Types: regular, deposit, deduction, other. Receipt: record of a payment.
- Reconciliation: matching receipts to bank statement lines by transaction ID.
- Ledger: append-only money entries, with two accounts per tenancy: rent (what the tenant owes) and deposit (what the landlord holds). Credit: extra money, kept in the ledger.
- Archive: block login and hide, keep the record. Waive: landlord cancels an unpaid invoice with a memo.
- Billing day: the day of the month invoices are generated. Payment period: days to pay before reconciliation runs.
