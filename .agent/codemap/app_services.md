# app/services
## app/services/access_control.py (65 lines)
  imports: app/models/property.py, app/models/property_assignment.py, app/models/user.py
  used by: app/routers/payments.py
  def get_accessible_property_ids L20
  def verify_property_access L40
## app/services/archive_service.py (50 lines)
  imports: app/models/house.py, app/models/invoice.py, app/models/property.py, app/models/tenant.py, app/models/user.py
  used by: app/routers/invoices.py, app/routers/tenants.py, app/services/house_service.py, app/services/tenant_service.py
  def archive_user L16
  def archive_property L22
  def archive_house L28
  def archive_tenant L34
  def archive_invoice L40
  def unarchive_tenant L46
## app/services/auth_service.py (112 lines)
  imports: app/core/config.py, app/core/database.py, app/core/security.py, app/models/user.py, app/schemas/token.py, app/schemas/user.py
  used by: app/api.py, app/core/roles.py, app/routers/auth.py, app/routers/houses.py, app/routers/invoices.py, app/routers/maintenance_bills.py, app/routers/payments.py, app/routers/properties.py, app/routers/tenants.py, app/routers/tokens.py, app/routers/transactions.py
  class AuthService L14
  def get_current_user L70
  def get_current_active_user L92
  def issue_access_token_from_refresh L97
## app/services/cascade_delete.py (106 lines)
  SYNTAX ERROR
## app/services/house_service.py (77 lines)
  imports: app/models/house.py, app/models/tenant_unit.py, app/models/user.py, app/schemas/house.py, app/services/archive_service.py
  used by: app/routers/houses.py
  class HouseService L12
## app/services/invoice_service.py (219 lines)
  imports: app/models/house.py, app/models/invoice.py, app/models/property.py, app/models/tenant.py, app/models/tenant_unit.py, app/models/utility.py, app/schemas/invoice.py, app/schemas/tenant.py, app/schemas/utility.py
  used by: app/routers/invoices.py
  class InvoiceService L20
## app/services/maintenance_service.py (119 lines)
  imports: app/models/house.py, app/models/maintenance_bill.py, app/models/property.py, app/models/tenant_unit.py, app/models/user.py, app/schemas/maintenance_bill.py
  used by: app/routers/maintenance_bills.py
  class MaintenanceService L15
## app/services/payment_service.py (77 lines)
  imports: app/models/invoice.py, app/models/payment.py, app/models/tenant_unit.py, app/schemas/payment.py
  used by: app/routers/payments.py, app/services/reconciliation_service.py
  class PaymentService L11
## app/services/property_assignment_service.py (98 lines)
  imports: app/models/property.py, app/models/property_assignment.py, app/models/user.py
  used by: app/routers/property_assignments.py
  class PropertyAssignmentService L11
## app/services/reconciliation_service.py (150 lines)
  imports: app/models/house.py, app/models/invoice.py, app/models/payment.py, app/models/tenant_unit.py, app/models/transaction.py, app/schemas/payment.py, app/schemas/transaction.py, app/services/payment_service.py
  def match_by_reference L38
  def _find_active_tenant_unit_by_house_number L62
  def _oldest_unpaid_invoice_for_unit L89
  def auto_match_by_house_number L98
  def run_full_reconciliation L133
## app/services/tenant_service.py (146 lines)
  imports: app/core/security.py, app/models/house.py, app/models/tenant.py, app/models/tenant_unit.py, app/models/user.py, app/schemas/tenant.py, app/services/archive_service.py
  used by: app/routers/tenants.py
  class TenantService L17
