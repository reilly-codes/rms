# Project rules (one line each). Keep under 100 characters. See write-rules skill.
R01 [00] Spec beats code. OPEN items and docs/pending.md: skip, list under PENDING, never guess.
R02 [00] KISS: simplest code, less code is better, no extra libraries or features.
R03 [00] Nothing is deleted. Archive with is_archived and archived_at. No hard deletes.
R04 [00] Money is integer cents, KES. Never float.
R05 [00] Every query filters by landlord first, then property.
R06 [00] No subscriptions, no M-Pesa STK push, no expenses module. Remove that code.
R07 [01] Login by email + password. Email and phone unique.
R08 [01] Set-password link: once, 24h. Reset link: once, 1h. Never reveal if an email exists.
R09 [01] Access token 15 min, refresh 7 days (rotated, revoked on logout/password change/archive).
R10 [01] Lock 15 min after 5 failed logins. Hash with argon2 or bcrypt.
R11 [01] Archived users cannot log in. Only the landlord restores.
R12 [02] One role per account. Permissions fixed per role (matrix in spec 02).
R13 [02] SuperUser creates the agency + its admin. Agency admin creates PMs and assigns them.
R14 [02] Landlord assigns properties to the agency, never to single PMs.
R15 [02] PM access = assigned to the PM AND property still assigned to the agency.
R16 [02] A property has at most one caretaker. No caretaker/agency = landlord manages.
R17 [02] Every route has a role check. Tenant sees only own data.
R18 [03] Only the landlord creates/archives properties and units.
R19 [03] Unit name unique within a property. Rent change applies to future invoices only.
R20 [03] Per-property settings are configurable by the landlord (billing day, payment period, water).
R21 [03] Find tenants through the property, never by scanning the tenant table.
R22 [03] Archive property only when all units are vacant and no tenants.
R23 [04] Each unit = separate tenancy with its own ledger and credit. Credit never shared.
R24 [04] Tenancy status: active, notice_given, ended. Tenant has no status.
R25 [04] Only the landlord ends a tenancy. Tenant account archived 2 weeks after the last one ends.
R26 [04] Deposit = deposit-type invoice. Each payment also adds + to the deposit account.
R27 [04] Deductions are charges (+) on a deduction invoice. Refund = what is left in the deposit account.
R28 [05] Monthly billing on the landlord's billing day. Invoices are drafts until sent.
R29 [05] Invoice number = RS + property code + counter (RSPA0001). Never reused or changed.
R30 [05] Invoice lines follow the ledger money rules. Total = sum of lines.
R31 [05] Invoice edit needs a reason. Locked after reconciliation; use adjustment entries.
R32 [05] Only the landlord waives an invoice, with a memo. No late fees.
R33 [06] Ledger is append-only. Mistake = reversal entry plus new entry.
R34 [06] Rent account: charge +, payment -, discount -. Deposit account: deposit_in +, applied -, refund -.
R35 [06] Balance = sum of entries. Never typed by hand. Credit lives in the ledger.
R36 [06] Entry + invoice status update happen in one DB transaction.
R37 [06] Receipt statuses: pending, confirmed, reversed. Only the creator edits, only while pending.
R38 [06] Credit goes to the oldest unpaid invoice first. Charges post when an invoice is sent.
R39 [07] Match by transaction ID only. Unique per landlord. Date within 3 days. Never guess.
R40 [07] Bank line without receipt: mark UNMATCHED and add to the Unmatched Excel.
R41 [07] Same statement twice must not post twice. Statement cycle follows the billing cycle.
R42 [08] Anyone can raise maintenance. Costs itemised. Time stamps set on each state change.
R43 [09] Audit log: who/what/which record, no financial or personal data. Email only for notices.
R44 [09] Reports cover one landlord only. PDF download and print.
R45 [10] pytest, unit + integration, coverage 82%. Test money, reconciliation, permissions first.
R46 [10] Uploads in private storage, served through the API with a role check. Max 10 MB.
R47 [10] No personal data in logs. HTTPS everywhere.
R48 [13] Keep tables lean. Helper columns landlord_id and property_id are set once, never edited.
R49 [10] README.md in the repo root. Docs are markdown in docs/. No deploy docs.
R50 [06] Ledger has two accounts per tenancy: rent and deposit. Balance of each = sum of its entries.
R51 [04] One tenant login can hold tenancies with several landlords. Tenant actions carry tenancy_id; check it belongs to the caller.
R52 [09] Email events: invoice sent, payment reminder, landlord intervention, maintenance, notices.
R53 [09] Payment reminders are automatic: on sending, then every reminder_period_days, max 3. Staff may also send one by hand.
