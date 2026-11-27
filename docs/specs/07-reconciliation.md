# Spec 07: reconciliation
- Landlord uploads the bank statement as Excel (.xlsx) for a property. The upload cycle follows the billing cycle that landlord set (see 03): one statement period = one billing cycle.
- Runs per property, automatically when the payment period ends.
- Match key: transaction ID only. M-Pesa and bank lines carry no reference field, so there is no house-number matching and no guessing.
- Transaction ID is unique per landlord (not system-wide). Search only inside the landlord's own transactions.
- Date may differ by up to 3 days. Amount is compared.
- Items without problems are processed. Items with problems raise an alert (email to landlord).
| Case | Action |
|---|---|
| ID and amount match, date within 3 days | Receipt confirmed, invoice paid, ledger posted |
| ID matches, amount lower | Alert. Invoice partly paid. Landlord steps in. Landlord, CT or PM can generate an invoice for the unpaid amount |
| ID matches, amount higher | Extra goes to tenant credit (that tenancy) |
| ID matches, date differs by more than 3 days | Alert |
| Bank line has no receipt | Skip it. Mark it UNMATCHED and add it to the Unmatched Transactions Excel file for the landlord |
| Receipt has no bank line | Stays pending. Alert |
- Same statement uploaded twice must not post twice (file hash). Each bank line is posted once, keyed by landlord + transaction ID.
## Bank statements
- Several banks, each with its own Excel columns. Start with Standard Chartered, Equity, Absa and Co-operative. More later.
- Fields taken from each statement: transaction ID, amount, date paid, and optionally the payment purpose (Verwendungszweck). Nothing else is stored.
- One small mapping per bank, kept in code, turns its columns into those fields. Adding a bank = adding one mapping.
OPEN: a sample statement from each of the 4 banks is needed to write the mappings.
