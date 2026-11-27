# Spec 04: tenants and tenancies
## Tenant
- Fields: name, phone, email, ID number, emergency contact (name, phone). No document uploads.
- A tenant record belongs to one landlord. The tenant has no status of its own.
- One tenant per unit. A person may rent several units.
- Each unit is a separate tenancy with its own ledger, invoices and credit. Credit is never shared between tenancies.
- One person = one login, even with several units or several landlords. The login links to one tenant record per landlord.
- The tenant sees all their own tenancies. Every action that affects a unit (view invoices, add a receipt, raise maintenance, request move-out) sends the tenancy_id. The server checks that the tenancy belongs to a tenant record linked to the logged-in user, then takes the landlord and property from the tenancy. Never trust a landlord or property id sent by a tenant.
## Tenancy
- Tenant + unit + start date + end date. Period of stay is recorded. "Key" = the unit assignment.
- Status: active, notice given, ended.
## Deposit
- The unit holds the preset deposit amount.
- A deposit is billed with an invoice of type deposit (amount from the unit; landlord may change it).
- Deposit payments are ordinary payments in the ledger, identified by the invoice type. They can come in installments. Each one also adds to the tenancy's deposit account (spec 06).
- Deposit held = balance of the tenancy's deposit account. It is never typed by hand.
## Move-out (no workflow)
1. Tenant asks to move out (recorded on the tenancy).
2. Landlord gives notice (status notice given) and is the only one who ends the tenancy (status ended).
3. Deductions (fixes and similar) go on an invoice of type deduction, one line per item. They are charges (plus).
4. The deposit held is applied to the deduction invoice (deposit applied).
5. What is left in the deposit account is paid out as the refund. A move-out summary shows: deposit received, deducted items (where there are any), refund paid.
6. Unit set to vacant.
7. Two weeks after the tenancy ends the tenant account is archived automatically and portal access removed. If the person has another active tenancy, the account stays active.
- Unpaid invoices stay open after move-out. Landlord may waive them or settle them with the deposit through the deduction invoice (spec 06, Deposit).
## Returning tenant
- Keep one tenant record. Landlord restores the account and creates a new tenancy. Old history stays.
