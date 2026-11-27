# Spec 03: properties and units
## Fields
- Property: name, location, address. Belongs to exactly one landlord.
- Unit (linked to a property): unit name, deposit (preset amount to be paid), rent, description.
- Unit name is unique within its property (not across properties).
- Unit status: vacant, occupied, under maintenance.
- Rent is fixed per unit. Only the landlord changes it; a change applies to future invoices only. Old invoices never change.
## Property settings (configurable by the landlord, per property)
Anything that can differ between properties is a setting the landlord controls. Settings live in their own table (see 13).
- Billing day: the day of the month invoices are generated. Billing is monthly only. If the month is shorter, use its last day.
- Payment period: days allowed to pay before reconciliation runs.
- Reminder period: days between automatic payment reminders (spec 09).
- Water method: flat or metered. Water rate.
- Which invoice line types are on (rent, water, housing fee, other).
- Only the landlord changes billing day, payment period, reminder period and water settings. Landlord, PM and caretaker may change which line types are on.
- New per-property attribute later = one new column in the settings table.
## Archive
- Only the landlord, and only when all units are vacant and there are no tenants.
- All related data is archived with it. Nothing is deleted.
## Reading tenants
- Tenants are always found through the property: property, then its units, then active tenancies, then tenants. Never scan the tenant table alone.
OPEN: bulk upload of units (Excel). Format spec to be written by the owner. Rule already decided: all or nothing, with an error report (row + reason). Do not build until the spec exists.
