---
name: permission-check
description: Add and verify role, agency and landlord checks on API routes. Use whenever a route is added or changed, or when asked to audit permissions.
---
# Permission check
Read the matrix in docs/specs/02-roles-permissions.md.

1. Every route has a role dependency (see `app/core/roles.py`). No public route except login, set-password, reset-password, health.
2. Roles: superuser, landlord, property manager (PM), caretaker, tenant. The agency admin is a PM with is_agency_admin.
3. Scope: landlord sees own data. Caretaker sees its one property. Tenant sees only own tenancies.
3b. Tenant routes take a tenancy_id (path or body). Check that it belongs to a tenant record whose user_id is the caller, then take landlord_id and property_id from the tenancy. Ignore any landlord or property id the tenant sends.
4. PM scope: the PM is assigned to the property AND the property is still assigned to the PM's agency. The agency admin sees all of the agency's properties.
5. Filter every query by landlord, then property. Never trust an id from the URL alone.
6. Return 403 for a wrong role, 404 for another landlord's record.
7. Audit: read `.agent/codemap/routes.md`, then `grep -L "require_\|RoleChecker\|get_current" app/routers/*.py` lists router files with no check.
8. Write one test per role for each route (skill write-tests).
9. Write the audit as a table: route | allowed roles | has check | fix. Do not change code unless asked.
