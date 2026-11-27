# Spec 05: invoices
## Billing
- Monthly. The landlord sets the billing day per property (see 03) and the payment period.
- The system generates one regular invoice per active tenancy on the billing day, as DRAFT.
- Due date = generation date + payment period. Reconciliation runs when the payment period ends.
- Landlord, caretaker or PM adds utilities, checks, confirms, then bulk sends with one button.
- Sent as email attachment, PDF.
## Invoice types
- regular: the monthly bill.
- deposit: the deposit due (spec 04).
- deduction: deposit deductions at move-out.
- other: anything else, such as a bill for an unpaid shortfall after reconciliation.
## Invoice lines
- Every invoice has lines. Line types: rent, water, housing_fee, other, maintenance, deposit, deposit_deduction.
- Lines follow all the money rules in 06: integer cents, never hard-deleted (archived), changes need a reason, locked after reconciliation.
- Total = sum of lines. The total is computed, not stored.
## Invoice number
Format `RS` + property code + counter, for example RSPA0001.
- RS is fixed. The property code is the property initial plus a tie-break letter (PA, PB).
- The counter is per property, 4 digits, +1 per invoice of any type, never reused, and grows longer after 9999.
- Assigned when the invoice is generated and never changes. Unique per landlord.
## States
draft -> sent (pending until reconciliation) -> partly paid / paid; waived.
## Edits
- Landlord, caretaker, PM may edit an invoice or its lines with a required reason (kept in invoice edits).
- A change to a sent invoice posts a reversal and a new charge in the ledger (06).
- After reconciliation the invoice is locked. Fix with adjustment entries.
## Unpaid
- Invoice stays open. The tenant gets payment reminders automatically, and staff can send one by hand (spec 09). No late fees, no penalties.
- Only the landlord can waive, with a memo note.
## Water
- Flat amount or calculated, chosen per property.
- Calculated: landlord enters meter readings (units used) per unit per cycle. System multiplies units by the property's water rate. No tiered rates.
## Maintenance charged to tenant
- Becomes a maintenance line on that tenant's next invoice.
