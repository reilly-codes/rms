# Spec 02: roles and permissions
## Roles
- SuperUser: everything, plus logs. Logs hold no financial data.
- Landlord: created by SuperUser. Owns properties, units, tenants, staff, finances, reports.
- Property manager (PM): belongs to one agency. Sees only the properties assigned to that PM (financials, tenants, maintenance, reports).
- Caretaker: created by landlord; tied to one landlord and one property; same work as a PM.
- Tenant: sees only own invoices, receipts, related maintenance. Can log in. One login can hold tenancies with several landlords. Every tenant action names the tenancy (tenancy_id), which tells the system which unit and landlord are affected.
- One role per account. Two roles = two accounts.
## Agency
1. SuperUser creates the agency together with its admin account (a PM account with is_agency_admin).
2. The landlord assigns a property to the agency (not to single PMs).
3. The agency admin creates PM accounts under the agency and assigns them to the agency's properties. A PM sees only what is assigned to that PM.
4. The agency admin sees all of the agency's properties and manages its PM accounts. Admin may archive them.
5. A PM has access only if the PM is assigned AND the property is still assigned to the agency. Removing the property from the agency cuts all its PMs off.
- An agency can be assigned properties by several landlords and sees only those.
## Assignment
- Assignments live in the property assignment table (a pivot: who or which agency is assigned to which property). Rows are revoked, never deleted.
- A property has at most one caretaker.
- No caretaker or no agency: the landlord manages the property directly.
- Archiving a caretaker or agency revokes its assignments; the landlord manages the property until reassigned. Past actions stay in records.
- Permissions are fixed per role for now.
## Matrix (L=landlord, PM, CT=caretaker, TN=tenant, AA=agency admin). Y=yes, N=no
| Action | L | PM | CT | TN |
|---|---|---|---|---|
| Create property/units | Y | N | N | N |
| Archive property/units | Y | N | N | N |
| Create tenants | Y | Y | Y | N |
| Create caretaker accounts | Y | N | N | N |
| Create PM accounts | N | AA only | N | N |
| Assign a property to an agency | Y | N | N | N |
| Assign an agency property to its PM accounts | N | AA only | N | N |
| Assign a property to a caretaker | Y | N | N | N |
| Change property settings (billing day, payment period, reminder period, water) | Y | N | N | N |
| Choose which invoice line types are on | Y | Y | Y | N |
| Edit invoices (reason required) | Y | Y | Y | N |
| Send invoices (bulk send) | Y | Y | Y | N |
| Send a payment reminder by hand (reminders are also automatic) | Y | Y | Y | N |
| Enter receipts | Y | Y | Y | Y |
| Upload bank statement | Y | N | N | N |
| Generate invoice for unpaid amount after reconciliation | Y | Y | Y | N |
| Waive invoice (memo required) | Y | N | N | N |
| Request move-out | N | N | N | Y |
| Give notice and end a tenancy | Y | N | N | N |
| Record deposit refund and deductions | Y | Y | Y | N |
| Raise maintenance request | Y | Y | Y | Y |
| Charge maintenance cost to tenant | Y | Y | Y | N |
| View reports | Y | Y | Y | N |
| Post messages to tenants | Y | Y | Y | N |
