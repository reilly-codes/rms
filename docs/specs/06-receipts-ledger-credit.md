# Spec 06: receipts, ledger, credit
## Receipts
- Fields: amount, payment method (bank or M-Pesa; no cash), transaction ID, date. Tenants also upload the receipt file.
- Entered by tenant, caretaker, PM or landlord.
- Statuses: pending, confirmed, reversed. Pending until reconciliation. Only its creator may edit it, only while pending. After that: reversal entries only.
- A transaction ID is used once per landlord.
- The system records payments. It does not take payments.
## Ledger
- One simple ledger per tenancy (single-entry). Append-only: never edit or delete.
- A tenancy has two accounts in its ledger: `rent` (what the tenant owes) and `deposit` (what the landlord holds).
- Rent account signs: charge positive. Payment and discount negative. Reversal = opposite of the entry it reverses. Adjustment is signed and needs a memo.
- Deposit account signs: deposit received is an addition (positive). Deposit applied to deductions and refund paid out are deductions (negative). Reversal = opposite.
- Entry types: rent account: charge, payment, discount, adjustment, reversal. Deposit account: deposit_in, deposit_applied, refund, reversal. Discount and adjustment need a memo.
- Entry fields: see 13 (LedgerEntry).
- Balance of each account = sum of that account's entries. Never typed by hand. No double-entry accounting.
- A mistake = reversal entry + new entry.
- Charges are posted when an invoice is sent. Deposit and deduction invoices follow the same rule.
- Posting entries and updating the invoice status happen in one database transaction.
- Invoice lines, deposits, refunds and water follow these same rules: integer cents, append-only, reason on every change.
## Credit
- Extra money paid stays as credit on that tenancy. No refunds of credit. Credit lives in the ledger, not in its own stored number.
- Applied to the oldest unpaid invoice first, then to future bills.
- Only the landlord adjusts credit, by a discount entry with a memo.
## Deposit
1. The deposit is billed with an invoice of type deposit. Like any invoice it is a charge (+) on the rent account when sent.
2. Each payment on a deposit invoice posts two linked entries in one transaction: payment (-) on the rent account (settles the invoice) and deposit_in (+) on the deposit account. Installments are fine.
3. Deposit held = balance of the deposit account.
4. At move-out the deductions (fixes and similar) are charges (+) on a deduction invoice, one line per item.
5. Apply the deposit to the deduction invoice: deposit_applied (-) on the deposit account and a matching payment (-) on the rent account. The amount is the smaller of the deposit held and the deductions.
6. The refund is what is left in the deposit account. Paying it out posts a refund (-) on the deposit account and takes it to zero.
7. If the deductions are more than the deposit held, the refund is zero and the rest of the deduction invoice stays unpaid.
8. The move-out summary lists: deposit received, each deducted item, refund paid.
Example (KES; the database stores cents):
- Rent account: +10,000 deposit invoice, -10,000 payment, +2,000 deduction invoice, -2,000 deposit applied. Balance 0.
- Deposit account: +10,000 deposit_in, -2,000 deposit_applied, -8,000 refund. Balance 0.
