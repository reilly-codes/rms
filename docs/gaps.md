| spec | rule | status | where | fix |
|---|---|---|---|---|
| 12:1 | Subscriptions and Account table | GAP | app/models/account.py, app/routers/subscriptions.py, app/services/subscription_service.py | remove all; move business_name to User |
| 12:2 | M-Pesa STK push | GAP | app/routers/mpesa.py, app/services/mpesa_service.py | remove all; keep M-Pesa on receipts |
| 12:3 | Broadcast module | OK | app/routers/broadcast.py | keep as notifications, email only |
| 12:4 | Hard deletes | GAP | app/services/cascade_delete.py | remove hard deletes; archive instead |
| 12:5 | Token lifetime and rotation | GAP | app/core/config.py, app/services/auth_service.py | access 15m, refresh 7d, rotation, revoke |
| 12:6 | Reconciliation matching | GAP | app/services/reconciliation_service.py | match transaction ID only |
| 12:7 | Tests coverage | GAP | tests/ | write from scratch to 82% |
| 12:8 | README and docs | GAP | README.md, docs/ | documentation in docs/ and root README |
| 12:9 | Money as integer cents | GAP | app/models/ | convert float columns to integer cents |
| 12:10 | Per-tenancy ledger | GAP | app/models/tenant.py | replace wallet_balance with ledger entries |
| 12:11 | System roles | GAP | app/core/roles.py | add SuperUser, agency, agency admin |
| 12:12 | Phone format & unique | GAP | app/models/user.py | phone unique and +254 format |
| 12:13 | Media files serving | GAP | app/main.py | serve private files through API with role check |
| 12:14 | Clean zip and unused pkgs | GAP | backend_clean.zip, requirements.txt | remove zip and unused packages |
| 12:15 | Expenses module | GAP | app/routers/expenses.py, app/services/expense_service.py | remove expenses |
| 12:16 | CI deploy domain | PENDING | app/main.py | ignore / pending domain setup |
| 12:17 | Tenant search by property | GAP | app/routers/tenants.py | find tenants through property |
