# Spec 09: notifications, reports, logs
## Notifications
- Channel: email only for now. WhatsApp and SMS later; do not build them now.
- Emails are sent in the background. A failed send is written to the system log and never blocks the action.
- System emails: set-password link and reset-password link (spec 01).
### Events that send an email
| Event | Who gets it | Content |
|---|---|---|
| Invoices sent (bulk send) | The tenant of each invoice | The invoice as a PDF attachment |
| Payment reminder (automatic, and by hand) | The tenant of each unpaid or partly paid invoice | Invoice number, amount still due, due date |
| Intervention required: reconciliation problems (amount lower, date differs, receipt without bank line, unmatched bank lines) | The landlord | Counts, plus a list of the items |
| Intervention required: unpaid invoices after reconciliation, to verify | The landlord | The list of unpaid invoices |
| Intervention required: a tenant asked to move out | The landlord | Tenant, unit, date |
| Maintenance request raised | The landlord, and the caretaker and PMs assigned to that property | Title, unit, priority |
| Maintenance status changed | The tenant who raised it or is affected | New status |
| Notice posted | The chosen recipients: one tenant, one property, or all tenants of the landlord | The notice text |
- Payment reminders are automatic:
  1. On invoice generation: when staff send the invoices, the tenant's invoice email (with amount and due date) is the first reminder.
  2. After a set period: a daily job sends a reminder every `reminder_period_days` (a landlord setting per property) while the invoice is sent or partly paid. Stop when it is paid, waived, or 3 automatic reminders were sent.
  3. Staff can also send a reminder by hand (button), for example after reconciliation.
- Each invoice keeps `last_reminder_at` and `reminder_count`.
### Notices (staff to tenants)
- Like a school system: staff (landlord, CT, PM) post notices; users also see them in the system. One-way.
- Recipients: one tenant, one property, or all tenants of a landlord.
- The existing broadcast module becomes this feature. Keep and adapt it. No read state and no subject line for now.
- Bulk SMS later.

## Reports
- Monthly income; utilities spend (water, housing fees); maintenance cost; empty units; tenants; paid and unpaid per tenant.
- Sortable tables. Download PDF and print.
- One landlord's data only. PM sees only managed properties. No platform-wide or cross-landlord reports.
- Filters: property and month (or date range) on every report; tenant and status on tenant reports.
- Columns: those named in the report (for example tenant, unit, invoiced, paid, balance). Screen, PDF and print show the same columns.
## Audit log and system log
- Audit log: who did what to which record, e.g. "caretaker id-xx edited invoice id-123". No financial values, no personal data.
- System log: how the system runs (errors, jobs). Never write personal data to it.
- Only the SuperUser sees logs.
- Money history lives in the ledger and invoice edit reasons.
- Audit log kept 2 years, system log 90 days. Database backed up daily, kept 30 days, restore tested every quarter. Financial records are never deleted.
