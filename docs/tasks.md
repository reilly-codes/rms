# Task order (one task = one branch = one short session)
Run a task with: `Use run-task for T07.` (see prompts.md). Order matters.
Each task names the ONE spec to read. Do not read other specs unless the task says so.

- [x] T01 Setup. Read: 00-overview. New branch. Copy the kit. Run skills map-codebase, then gap-report (strong model).
- [x] T02 Test base. Read: 10-quality. Keep tests/conftest.py. First tests: login, one property route, one tenant route.
- [x] T03 Remove subscriptions and the Account table. Read: 12-codebase-gaps rows 1. Models, schemas, router, service, scripts/run_subscription_check.py, router include in app/api.py, settings. Move business_name to User with a data-copying migration.
- [x] T04 Remove M-Pesa STK push. Read: 12 row 2. Router, service, models, schemas, MPESA settings, router include. Keep M-Pesa as a payment method on receipts. Migration.
- [x] T05 Remove expenses. Read: 12 row 15. Models, schemas, router, service, router include. If real expense rows exist, export to CSV first. Migration.
- [x] T06 Archive instead of delete. Read: 12 row 4 and 13 (rules). Add is_archived and archived_at where 13 says. Replace every hard delete. Hide archived rows from lists. Block login for archived users. Delete services/cascade_delete.py last. Migration.
- [x] T07 Tokens. Read: 01-auth. Access 15 min, refresh 7 days, rotation, revoke. Tests.
- [x] T08 Users. Read: 01-auth and 13 (User, PasswordToken, RefreshToken). Phone unique and +254, set-password and reset links, login lock.
- [x] T09 Money to integer cents. Read: 13 (rules, each money column). Migration for every float money column. Tests for rounding and display.
- [x] T10 Ledger. Read: 06 and 13 (LedgerEntry). Replace Tenant.wallet_balance with ledger entries. Use skill money-ledger-rules. Two accounts: rent and deposit.
- [x] T11 Tenancy and units. Read: 04 and 13 (Tenancy, House, Tenant). Rename tenant_unit to tenancy. Status fields. Rename house number to name, unique per property. Remove Tenant.status and Tenant.role_id. Tenants found through properties. Tenant.user_id is no longer unique (unique with landlord_id); tenant routes take tenancy_id.
- [x] T12 Property settings. Read: 03 and 13 (Property, PropertySettings). Settings table, billing day, payment period, reminder period, water, line types.
- [x] T13 Invoices. Read: 05 and 13 (Invoice, InvoiceLine, InvoiceEdit, WaterReading). Types, statuses, lines, numbers RSPA0001, edits with reasons, lock after reconciliation, deposit and deduction invoices, move-out summary.
- [ ] T14 Reconciliation. Read: 07 and 13 (Payment, Transaction, Statement). Transaction ID only, per landlord. Slim Transaction. Statement table. Bank mappings only for banks that have a sample file (pending P02). Unmatched Excel. Alerts by email.
- [ ] T15 Roles and agencies. Read: 02 and 13 (Role, User, Agency, PropertyAssignment). SuperUser, agency, agency admin, assignment pivot. Use skill permission-check. Matrix tests.
- [ ] T16 Maintenance. Read: 08 and 13 (MaintenanceRequest, MaintenanceItem). Items, states, priority, time stamps, charge to tenant.
- [ ] T17 Notifications. Read: 09. Adapt the broadcast module for notices. Build the email events in the table in spec 09, including the daily job for automatic payment reminders. Email only.
- [ ] T18 Private files. Read: 10 (Files). Stop serving the media folder publicly. Serve through the API with a role check.
- [ ] T19 Cleanup and indexes. Read: 13 (Query rules). Remove backend_clean.zip and unused packages. Add the indexes. Check .gitignore.
- [ ] T20 Tests to 82%, README.md in the repo root, markdown docs in docs/, ADRs. Read: 10-quality. Use skill update-docs.