# app/routers
## app/routers/__init__.py (26 lines)
  used by: app/api.py
## app/routers/auth.py (66 lines)
  imports: app/core/database.py, app/core/security.py, app/models/user.py, app/schemas/user.py, app/services/auth_service.py
  def login_for_access_token L25
  def refresh_access_token L46
  def logout L56
  def update_password L61
  route POST /token -> login_for_access_token L25
  route POST /token/refresh -> refresh_access_token L46
  route POST /token/logout -> logout L56
  route POST /token/change-password -> update_password L61
## app/routers/broadcast.py (75 lines)
  imports: app/core/database.py, app/models/tenant.py, app/routers/users.py, app/schemas/broadcast.py
  def send_broadcast_to_user L26
  route POST /broadcast/send -> send_broadcast_to_user L26
## app/routers/houses.py (106 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/house.py, app/models/property.py, app/models/user.py, app/routers/properties.py, app/schemas/house.py, app/services/auth_service.py, app/services/house_service.py
  def get_all_units_in_property L27
  def get_single_property_unit L47
  def create_property_unit L75
  def edit_property_unit L86
  def delete_property_unit L98
  route GET /properties/{property_id}/houses/all -> get_all_units_in_property L27
  route GET /properties/{property_id}/houses/{house_id} -> get_single_property_unit L47
  route POST /properties/{property_id}/houses/create -> create_property_unit L75
  route PATCH /properties/{property_id}/houses/{house_id} -> edit_property_unit L86
  route DELETE /properties/{property_id}/houses/{house_id} -> delete_property_unit L98
## app/routers/invoices.py (153 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/house.py, app/models/invoice.py, app/models/property.py, app/models/tenant_unit.py, app/models/user.py, app/schemas/invoice.py, app/services/archive_service.py, app/services/auth_service.py, app/services/invoice_service.py
  def get_all_invoices L27
  def show_single_invoice L61
  def generate_tenant_rent_invoices L81
  def edit_specific_rent_invoice L92
  def archive_rent_invoice L103
  def bulk_upload_old_rent_invoices L120
  route GET /invoices/rent/all -> get_all_invoices L27
  route GET /invoices/rent/{invoice_id} -> show_single_invoice L61
  route POST /invoices/generate/rent/{hse_id} -> generate_tenant_rent_invoices L81
  route PATCH /invoices/rent/{invoice_id}/edit -> edit_specific_rent_invoice L92
  route DELETE /invoices/rent/{invoice_id} -> archive_rent_invoice L103
  route POST /invoices/rent/bulk/upload -> bulk_upload_old_rent_invoices L120
## app/routers/maintenance_bills.py (73 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/maintenance_bill.py, app/models/user.py, app/schemas/maintenance_bill.py, app/services/auth_service.py, app/services/maintenance_service.py
  def get_all_maintenance_requests L27
  def report_new_maintenance_issue L39
  def edit_maintenance_issue_status L52
  def update_maintenance_operational_costs L63
  route GET /maintenance/all -> get_all_maintenance_requests L27
  route POST /maintenance/report -> report_new_maintenance_issue L39
  route PATCH /maintenance/edit-status/{maintenance_id} -> edit_maintenance_issue_status L52
  route PATCH /maintenance/update-costs/{maintenance_id} -> update_maintenance_operational_costs L63
## app/routers/payments.py (200 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/house.py, app/models/invoice.py, app/models/payment.py, app/models/property.py, app/models/tenant.py, app/models/tenant_unit.py, app/models/user.py, app/schemas/payment.py, app/services/access_control.py, app/services/auth_service.py, app/services/payment_service.py
  def create_payment L37
  def get_tenant_payments L47
  def get_payments_dashboard_summary L99
  def edit_payment L178
  route POST /payments/process/payment -> create_payment L37
  route GET /payments/me -> get_tenant_payments L47
  route GET /payments/summary -> get_payments_dashboard_summary L99
  route PATCH /payments/edit/payment/{payment_id} -> edit_payment L178
## app/routers/properties.py (97 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/property.py, app/models/user.py, app/schemas/property.py, app/services/auth_service.py
  used by: app/routers/houses.py, app/routers/tenants.py
  def get_properties_by_landlord L24
  def get_individual_property L35
  def create_property L54
  def edit_property L71
  route GET /properties/all -> get_properties_by_landlord L24
  route GET /properties/{property_id} -> get_individual_property L35
  route POST /properties/create -> create_property L54
  route PATCH /properties/{property_id} -> edit_property L71
## app/routers/property_assignments.py (68 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/user.py, app/schemas/property_assignment.py, app/services/property_assignment_service.py
  def assign_caretaker_or_manager L23
  def assign_property_manager_by_email L34
  def list_my_assignments L48
  def revoke_assignment L61
  route POST /property-assignments -> assign_caretaker_or_manager L23
  route POST /property-assignments/by-email -> assign_property_manager_by_email L34
  route GET /property-assignments/mine -> list_my_assignments L48
  route DELETE /property-assignments/{assignment_id} -> revoke_assignment L61
## app/routers/reconciliation.py (38 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/user.py
  def reconciliation L17
  route POST /reconciliation/run -> reconciliation L17
## app/routers/tenants.py (164 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/house.py, app/models/property.py, app/models/tenant.py, app/models/tenant_unit.py, app/models/user.py, app/routers/properties.py, app/schemas/tenant.py, app/services/archive_service.py, app/services/auth_service.py, app/services/tenant_service.py
  def create_tenant L31
  def get_all_tenants L47
  def get_current_tenant L69
  def get_single_tenant L113
  def edit_tenant_details L135
  def archive_tenant_endpoint L145
  route POST /tenants/create/properties/{property_id} -> create_tenant L31
  route GET /tenants/all -> get_all_tenants L47
  route GET /tenants/me -> get_current_tenant L69
  route GET /tenants/{tenant_id} -> get_single_tenant L113
  route PATCH /tenants/{tenant_id}/edit -> edit_tenant_details L135
  route DELETE /tenants/{tenant_id} -> archive_tenant_endpoint L145
## app/routers/tokens.py (65 lines)
  imports: app/core/database.py, app/core/security.py, app/schemas/user.py, app/services/auth_service.py
  def login_for_access_token L24
  def refresh_access_token L48
  def logout L63
  route POST /token -> login_for_access_token L24
  route POST /token/refresh -> refresh_access_token L48
  route POST /token/logout -> logout L63
## app/routers/transactions.py (124 lines)
  imports: app/core/database.py, app/core/roles.py, app/models/transaction.py, app/models/user.py, app/schemas/transaction.py, app/services/auth_service.py
  def get_all_transactions L25
  def upload_bank_statement L50
  route GET /transactions/all -> get_all_transactions L25
  route POST /transactions/upload -> upload_bank_statement L50
## app/routers/users.py (376 lines)
  SYNTAX ERROR
  used by: app/routers/broadcast.py
