---
name: money-ledger-rules
description: Rules for any code touching invoices, invoice lines, receipts, payments, deposits, credit, balances, reconciliation or the ledger. Use for EVERY money change, before writing code.
---
# Money and ledger rules
Read docs/specs/06-receipts-ledger-credit.md first (and 07 for reconciliation).

1. Amounts are integer cents. Never float. Convert only at the edge (input, display).
2. One ledger per tenancy. Append only. Never UPDATE or DELETE a ledger row.
3. Two accounts per tenancy. Rent: charge +, payment -, discount -, adjustment signed with a memo. Deposit: deposit_in +, deposit_applied -, refund -. Reversal = opposite of the entry it reverses.
4. Balance of each account = sum of its entries. Credit = negative rent balance. Never store or type a balance by hand.
5. A mistake = reversal entry + new entry.
6. Put the entry and the invoice status change in ONE database transaction.
7. Charges post when an invoice is sent, not while it is a draft.
8. Deposit: a payment on a deposit-type invoice posts two entries (payment - on rent, deposit_in + on deposit). Deductions = charges + on a deduction invoice. Apply the deposit to them (deposit_applied -, matching payment -). Refund = what is left in the deposit account.
9. Invoice lines follow the same rules: cents, archive instead of delete, a reason for every change, locked after reconciliation.
10. Idempotent: the same transaction ID can never post twice for a landlord.
11. Credit goes to the oldest unpaid invoice first. Credit is never shared between tenancies.
12. No late fees. Waive = landlord only, memo required.
13. Reconciliation matches by transaction ID only. Never guess.
14. Tests: normal, zero, overpay, underpay, duplicate, reversal (skill write-tests).
