# Spec 13: data models (final draft)
Built from the existing code (app/models, app/schemas, Alembic) and specs 01 to 12. All earlier [?] items are decided. What is still pending is in ../pending.md.
Status words: exists (in code, no change) | CHANGE | NEW | REMOVE.
Agent: read only the entity you need (search for its `## ` heading).

## Rules for every table
- id is a UUID (Role id is an int). Money is integer cents (KES). Times are UTC.
- Nothing is hard-deleted. Tables marked "archive" have `is_archived` (bool) and `archived_at` (datetime, null).
- Helper columns `landlord_id` and `property_id` are set once when a row is created, from the tenancy or property, and never edited. They exist so queries filter by landlord and property without long joins.

## Query rules (speed and load)
- Always filter by landlord_id first, then property_id.
- Tenants are found through properties: property, units (house), active tenancies, tenants. Never scan the tenant table alone. Tenant list endpoints take a property_id (or a landlord_id).
- Unique and index rules:
  - house: unique (property_id, name)
  - tenant: unique (landlord_id, user_id), unique (landlord_id, national_id), unique (landlord_id, email)
  - tenancy: index (property_id, status), index (tenant_id), index (hse_id)
  - invoice: unique (landlord_id, invoice_number), index (property_id, status, period_start)
  - payment: unique (landlord_id, transaction_ref), index (property_id, status)
  - transaction: unique (landlord_id, transaction_reference), index (landlord_id, transaction_status)
  - statement: unique (property_id, file_hash), index (property_id, period_start)
  - ledger_entry: index (tenancy_id, account, entry_date), index (property_id)
  - maintenance_request: index (property_id, status)
  - property_assignment: unique active (property_id, agency_id), unique active (property_id, user_id)
  - audit_log: index (created_at)

## Enums (final)
- InvoiceType: regular, deposit, deduction, other
- InvoiceStatus: draft, sent, partly_paid, paid, waived
- LineType: rent, water, housing_fee, other, maintenance, deposit, deposit_deduction
- PaymentStatus: pending, confirmed, reversed
- PaymentMethod: bank, mpesa
- TransactionStatus: PENDING, MATCHED, UNMATCHED
- HouseStatus: VACANT, OCCUPIED, MAINTENANCE
- TenancyStatus: active, notice_given, ended
- MaintenanceStatus: open, assigned, in_progress, resolved, closed
- Priority: high, medium, low
- LedgerAccount: rent, deposit
- LedgerType: rent account: charge, payment, discount, adjustment, reversal. Deposit account: deposit_in, deposit_applied, refund, reversal
- Bank: standard_chartered, equity, absa, cooperative
- WaterMethod: flat, metered

## Role
| field | type | status | note |
|---|---|---|---|
| id | int | exists | 1 landlord, 2 caretaker, 3 tenant, 4 property manager, 5 superuser (NEW) |
| name | str unique | exists | |
| description | str | exists | |

## User (table user)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| name | str | exists | |
| email | str unique | exists | lowercase, trimmed |
| tel | str unique | CHANGE | +254 format |
| role_id | int FK role | exists | one role per account |
| hashed_password | str | exists | argon2 or bcrypt |
| disabled | bool | REMOVE | replaced by is_archived |
| is_archived, archived_at | | NEW | archived user cannot log in |
| created_at | datetime | exists | |
| landlord_id | uuid FK user, null | exists | caretakers and tenant users |
| business_name | str null | NEW | landlord profile. Replaces Account.business_name |
| agency_id | uuid FK agency, null | NEW | PM users |
| is_agency_admin | bool | NEW | default false |
| failed_logins, locked_until | | NEW | lock 15 min after 5 failures |

## PasswordToken NEW
id, user_id, kind (set or reset), token_hash, expires_at (set 24h, reset 1h), used_at null. Works once. Never store the raw token.

## RefreshToken NEW
id, user_id, token_hash, expires_at (7 days), revoked_at null, replaced_by null. Revoke on logout, password change, archive. Rotate on use.

## Agency NEW
id, name, email, tel, created_by (SuperUser), created_at, archive.

## PropertyAssignment (existing table, kept as the pivot)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| property_id | FK property | exists | |
| user_id | FK user, null | CHANGE | a caretaker, or a PM of an agency that holds the property |
| agency_id | FK agency, null | NEW | the agency. Exactly one of user_id or agency_id is set |
| assigned_by_id | FK user | exists | landlord (agency and caretaker rows) or agency admin (PM rows) |
| created_at | datetime | exists | |
| revoked_at | datetime null | exists | null = active |
Rules: at most one active caretaker row per property. A PM row is valid only while the agency row for that property is active.

## Property
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| name | str | exists | |
| location | str | NEW | |
| address | str | exists | |
| landlord_id | FK user | exists | |
| created_at | datetime | exists | |
| code | str(2) | NEW | property initial + tie-break letter (PA, PB). Unique per landlord |
| next_invoice_no | int | NEW | counter, starts at 1, raised inside the invoice-creating transaction |
| is_archived, archived_at | | NEW | only when all units are vacant and no tenants |

## PropertySettings NEW (one row per property, landlord controls it)
| field | type | note |
|---|---|---|
| property_id | PK, FK property | |
| billing_day | int 1 to 31 | monthly only. Short month: use the last day |
| payment_period_days | int | days to pay before reconciliation |
| reminder_period_days | int | days between automatic payment reminders |
| water_method | enum | flat or metered |
| water_rate_cents | int | the flat amount, or the rate per unit |
| line_types_on | list of LineType | which line types appear on invoices |
| updated_by, updated_at | | |
New configurable attribute later = one new column here. Default values: see pending.md.

## House (unit)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| property_id | FK property | exists | |
| number | str | CHANGE | rename to `name` (unit name). Unique per property |
| rent | float | CHANGE | rent_cents int |
| deposit | float | CHANGE | deposit_cents int. The preset amount to be paid |
| description | str | exists | |
| status | enum | exists | |
| created_at | datetime | exists | |
| is_archived, archived_at | | NEW | |

## Tenant
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| user_id | FK user, null | CHANGE | null = tenant without login. Not unique on its own: one login links to one tenant record per landlord. Unique (landlord_id, user_id) |
| landlord_id | FK user | NEW | |
| name, email, tel | | exists | email nullable, unique per landlord (the login email on User stays unique system-wide) |
| national_id | str null | exists | unique per landlord |
| emergency_contact_name, emergency_contact_tel | | NEW | |
| created_at | datetime | exists | |
| role_id | | REMOVE | inherited from UserBase by accident. The role is on User |
| status | enum | REMOVE | the tenancy has the status |
| wallet_balance | float | REMOVE | credit comes from the ledger |
| is_archived, archived_at | | NEW | archive 2 weeks after the last tenancy ends |

## Tenancy (rename table tenant_unit to tenancy)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| tenant_id | FK tenant | exists | |
| hse_id | FK house | exists | one active tenancy per unit |
| property_id | FK property | NEW | helper column |
| rent_begin | datetime | exists | |
| rent_end | datetime null | exists | |
| date_created | datetime | exists | |
| status | enum | NEW | active, notice_given, ended |
| move_out_requested_at | datetime null | NEW | set by the tenant |
| notice_given_at | datetime null | NEW | by the landlord |
| ended_at, ended_by | | NEW | only the landlord |
| is_archived, archived_at | | NEW | |
No deposit columns: the deposit is invoices and payments in the ledger.

## Invoice
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| tenant_unit_id | FK tenancy | exists | rename tenancy_id |
| landlord_id, property_id | FK | NEW | helper columns |
| invoice_number | str | NEW | RSPA0001 format (spec 05). Unique per landlord |
| invoice_type | enum | NEW | regular, deposit, deduction, other |
| status | enum | CHANGE | draft, sent, partly_paid, paid, waived |
| period_start, period_end | date | NEW | the billing cycle |
| date_of_gen | datetime | exists | |
| date_due | datetime | exists | generation + payment period |
| comments | str null | exists | |
| updated_at | datetime null | exists | |
| created_by | FK user | NEW | |
| sent_at, sent_by | | NEW | charges are posted to the ledger here |
| reconciled_at | datetime null | NEW | locked after this |
| last_reminder_at | datetime null | NEW | time of the last payment reminder |
| reminder_count | int | NEW | automatic reminders sent, default 0. Stop at 3 |
| waived_by, waived_at, waive_memo | | NEW | landlord only, memo required |
| rent_amount, amount | float | REMOVE | the total is the sum of lines |
| is_archived, archived_at | | NEW | |

## InvoiceLine (extends the existing UtilityBill table)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| invoice_id | FK invoice | exists | |
| bill_type | enum | CHANGE | rename line_type: LineType |
| description | str null | NEW | |
| amount | float | CHANGE | amount_cents |
| date_gen | datetime | exists | rename created_at |
| created_by | FK user | NEW | |
| is_archived, archived_at | | NEW | never hard-deleted |
Same money rules as the ledger (spec 06).

## InvoiceEdit NEW
id, invoice_id, line_id null, edited_by, reason (required), edited_at. The audit log has no financial data, so the reason lives here.

## WaterReading NEW
id, house_id, property_id, period_start, units_used (numeric), entered_by, created_at. Unique (house_id, period_start).

## Payment (receipt)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| landlord_id, property_id | FK | NEW | helper columns |
| tenancy_id | FK tenancy | NEW | |
| invoice_id | FK null | exists | a deposit payment points to a deposit-type invoice |
| amount_paid | float | CHANGE | amount_cents (the ledger entry is negative) |
| transaction_ref | str | exists | unique per landlord |
| status | enum | CHANGE | pending, confirmed, reversed |
| payment_method | enum | NEW | bank or mpesa |
| date_paid | datetime | exists | |
| created_by | FK user | exists | only the creator edits it, only while pending |
| transaction_id | FK transaction null | exists | the one link to the bank line |
| receipt_file_path | str null | NEW | private storage path |
| reversal_of | FK payment null | NEW | |
| created_at, updated_at | | exists | |
| tenant_id | | REMOVE | use tenancy_id |
| rent_allocated, utilities_allocated | float | REMOVE | allocation is in the ledger |

## Transaction (bank statement line)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| landlord_id | FK user | NEW | unique with transaction_reference |
| statement_id | FK statement | NEW | |
| transaction_reference | str | exists | the transaction ID. Unique per landlord |
| transaction_date | datetime | exists | date paid |
| amount | float | CHANGE | amount_cents |
| narrative | str null | CHANGE | optional Verwendungszweck. Rename of raw_narrative |
| transaction_status | enum | CHANGE | PENDING, MATCHED, UNMATCHED (IGNORED is replaced) |
| source, house_number, phone_number, payer_name, matched_payment_id | | REMOVE | |

## Statement (uploaded Excel) NEW
id, landlord_id, property_id, bank (enum), period_start, period_end (from the property's billing cycle), file_path (private storage), file_hash, uploaded_by, uploaded_at. Landlord only. One small mapping per bank lives in code (spec 07).

## LedgerEntry NEW (one ledger per tenancy, two accounts, append only)
| field | type | note |
|---|---|---|
| id | uuid | |
| tenancy_id | FK | |
| property_id | FK | helper column |
| account | enum | rent or deposit |
| entry_type | enum | rent: charge, payment, discount, adjustment, reversal. deposit: deposit_in, deposit_applied, refund, reversal |
| amount_cents | int | signed. Rent: charge +, payment -, discount -. Deposit: deposit_in +, deposit_applied -, refund -. Reversal = opposite of the reversed entry |
| entry_date | datetime | |
| invoice_id, payment_id | FK null | link |
| reverses_entry_id | FK null | |
| linked_entry_id | FK null | the other half of a pair (deposit payment, deposit applied) |
| memo | str null | required for discount and adjustment |
| created_by | FK user | |
| created_at | datetime | |
Never updated or deleted. Balance of an account = sum of its entries. Credit = negative rent balance. Deposit held = deposit account balance.

## MaintenanceRequest (existing table: MaintenanceBill)
| field | type | status | note |
|---|---|---|---|
| id | uuid | exists | |
| property_id | FK | NEW | |
| hse_id | FK house, null | CHANGE | optional |
| title, description | | exists | |
| priority | enum | NEW | |
| status | enum | CHANGE | open, assigned, in_progress, resolved, closed |
| raised_by | FK user | NEW | |
| charged_to_tenancy_id | FK null | NEW | only after agreement with the tenant |
| date_raised | datetime | exists | rename created_at |
| updated_at, assigned_at, started_at, resolved_at, closed_at | datetime null | NEW | set by the system on each state change |
| labor_cost, parts_cost, total_amount | float | REMOVE | replaced by items |

## MaintenanceItem NEW
id, request_id, item, amount_cents, created_by, created_at.

## Notice (existing: broadcast schema, no table)
id, landlord_id, sender_id, scope (tenant, property, all), property_id null, tenant_id null, subject null, body, created_at. Email only for now. No read state yet.

## AuditLog NEW
id, actor_user_id, action, entity_type, entity_id, created_at. No financial values, no personal data. SuperUser only. Kept 2 years.

## REMOVE (decided)
- Account (table, model, schema, AccountType), Subscription, MpesaSTKRequest, Expense
- Tenant.wallet_balance, Tenant.status, Tenant.role_id
- Transaction.house_number, source, phone_number, payer_name, matched_payment_id
- User.disabled, Payment.tenant_id, Payment.rent_allocated, utilities_allocated
- Invoice.rent_amount, amount; MaintenanceBill labor_cost, parts_cost, total_amount
- MessageType WHATSAPP and SMS (later)
- All cascade-delete code
