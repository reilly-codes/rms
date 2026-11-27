# Pending items (nothing here blocks the rest of the work)
Agent: skip these, never guess, and list them under PENDING in your reply. Owner: fill them in when ready, then delete the line.

## Needs the owner
- P01 (resolved 2026-11-19) Notification events are defined in spec 09: invoices, payment reminders, landlord intervention, maintenance, notices.
- P02 One sample statement Excel from each bank (Standard Chartered, Equity, Absa, Co-operative), with private data removed. Needed to write the 4 bank mappings. (spec 07)
- P03 Bulk upload of units: the owner writes the format spec. Rule already decided: all or nothing, error report with row and reason. (spec 03)
- P04 (resolved 2026-11-19) Data Protection Commissioner registration: the owner decided no registration is needed. (spec 10)

## Assumptions made while finalizing (change them if wrong)
- P05 (resolved 2026-11-18) Deposit and refund signs: the ledger has two accounts, rent and deposit. See spec 06, Deposit.
- P06 Charges are posted to the ledger when an invoice is sent, not when it is generated as a draft. (spec 06)
- P07 Due date = generation date + payment period. Reconciliation runs when the payment period ends. (spec 05)
- P08 Defaults for new properties: billing day 1, payment period 7 days, reminder period 3 days. The landlord changes them. (spec 03)
- P09 An unpaid shortfall after reconciliation is billed as an invoice of type other. (spec 05)
- P10 Electricity and other utilities use the line type other with a description. Add a separate line type later if wanted. (spec 05)
- P11 Move-out summary: a PDF and an on-screen view listing deposit received, deducted items, refund paid. (spec 04)
- P12 (resolved 2026-11-19) One account per person, even with several units or landlords. The tenancy id is sent with every action to say which unit is affected. (specs 01, 02, 04, 13)
- P13 Tenant ID number is unique per landlord, not system-wide. (spec 13)
- P14 Role id 5 = SuperUser. The agency admin is a PM account with the is_agency_admin flag. Agency has name, email, tel. (spec 13)
- P15 Notices have no read state and no subject for now. (spec 09)
- P16 Invoice total is computed from lines, not stored. (spec 05)
- P17 Linking a tenant to an existing login: when staff add a tenant whose email or phone matches an existing tenant login, the new tenant record is linked to that login with no consent step. The tenant then sees that landlord's invoices in the same account. (spec 01)
- P18 Payment reminders are automatic (owner, 2026-11-19): on sending the invoice, then every reminder period while unpaid. Assumed: "on invoice generation" means when staff send the invoices (they stay drafts until sent); at most 3 automatic reminders per invoice; a manual button stays as an extra. (spec 09)
- P19 (confirmed 2026-11-19) A tenant's move-out request counts as "intervention required" for the landlord. (spec 09)
- P20 (confirmed 2026-11-19) A new maintenance request notifies the landlord and the property's caretaker and assigned PMs. A status change notifies the tenant. (spec 09)
- P21 (confirmed 2026-11-19) Your message ended at "and notices to". I assumed notices go to tenants (one tenant, one property, or all). (spec 09)
- P22 (confirmed 2026-11-19) Emails are sent in the background. A failed send is logged and does not block the action. (spec 09)
