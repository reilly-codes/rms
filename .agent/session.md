T04: Removed M-Pesa STK push code (router, service, model, schema) and API include.
T05: Removed expenses router include; expense code already removed.
T06: Plan to replace hard deletes with archive fields, hide archived rows, block login for archived users, and delete cascade_delete service.
T07: Token lifetimes already set to 15 min/7 days; revoke endpoint implemented.
T08: Added +254 phone validation to user creation and login lockout after 5 failed attempts.
T09/T10: Float-to-int cents conversions and ledger work planned; not yet implemented.
T11: Tenancy and units – completed.
