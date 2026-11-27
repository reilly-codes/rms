# Spec 12: code vs spec, with the owner's decisions
Seen in a quick read of github.com/reilly-codes/rms (main, commit a18b835, 12 Nov 2026). Verify before acting. Task order: docs/tasks.md. Model details: 13-data-models.md.

| # | Code today (file) | Decision |
|---|---|---|
| 1 | Subscriptions and the Account table (models, schemas, routers, services/subscription_service.py, scripts/run_subscription_check.py) | REMOVE all. business_name moves to the landlord's user profile |
| 2 | M-Pesa STK push (routers/mpesa.py, services/mpesa_service.py, models, schemas) | REMOVE all |
| 3 | Broadcast module | KEEP as notifications. Email only for now |
| 4 | Hard deletes (services/cascade_delete.py, routers/users.py, routers/tenants.py, house_service.py:74, expense_service.py:152). Written by a developer whose access was later revoked | REMOVE all. Archive instead |
| 5 | Tokens: access 12 hours, refresh 24 hours (core/config.py) | Spec 01: 15 minutes and 7 days, rotated, revoked |
| 6 | Reconciliation matches transaction reference, then auto-matches by house number | Transaction ID only. Remove house-number matching and the column |
| 7 | No tests | Write from scratch, 82% |
| 8 | No README or docs | README.md and markdown docs. No deploy docs |
| 9 | Money is float | Integer cents |
| 10 | Credit = Tenant.wallet_balance | Per-tenancy ledger |
| 11 | core/roles.py: 4 roles, no SuperUser, no agency | Add SuperUser, agency, agency admin |
| 12 | tel has no unique rule | Phone unique |
| 13 | Media folder served publicly (main.py) | Private files through the API |
| 14 | backend_clean.zip committed; python-jose listed but not imported | Remove |
| 15 | Expenses module | REMOVE. Repairs are maintenance costs |
| 16 | CI deploy workflow, production URL in main.py | Ignore. Domain was taken down |
| 17 | Tenant table searched on its own | Find tenants through the property (spec 03) |
