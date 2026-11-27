# app/models
## app/models/base.py (1 lines)
## app/models/house.py (19 lines)
  imports: app/models/property.py, app/models/tenant_unit.py, app/schemas/house.py
  used by: app/api.py, app/models/maintenance_bill.py, app/models/property.py, app/models/tenant_unit.py, app/routers/houses.py, app/routers/invoices.py, app/routers/payments.py, app/routers/tenants.py, app/schemas/maintenance_bill.py, app/services/archive_service.py, app/services/house_service.py, app/services/invoice_service.py, app/services/maintenance_service.py, app/services/reconciliation_service.py, app/services/tenant_service.py, tests/routers/test_tenants.py
  class House(HouseBase) [TABLE] L11
## app/models/invoice.py (20 lines)
  imports: app/models/payment.py, app/models/tenant_unit.py, app/models/utility.py, app/schemas/invoice.py
  used by: app/models/payment.py, app/models/tenant_unit.py, app/models/utility.py, app/routers/invoices.py, app/routers/payments.py, app/services/archive_service.py, app/services/invoice_service.py, app/services/payment_service.py, app/services/reconciliation_service.py
  class Invoice(InvoiceBase) [TABLE] L12
## app/models/maintenance_bill.py (12 lines)
  imports: app/models/house.py, app/schemas/maintenance_bill.py
  used by: app/routers/maintenance_bills.py, app/services/maintenance_service.py
  class MaintenanceBill(MaintenanceBillBase) [TABLE] L9
## app/models/payment.py (39 lines)
  imports: app/models/invoice.py, app/models/transaction.py
  used by: app/models/invoice.py, app/models/transaction.py, app/routers/payments.py, app/schemas/payment.py, app/services/payment_service.py, app/services/reconciliation_service.py
  class PaymentStatus(str, Enum) L12
  class PaymentBase(SQLModel) L16
  class Payment(PaymentBase) [TABLE] L29
## app/models/property.py (19 lines)
  imports: app/models/house.py, app/models/user.py, app/schemas/property.py
  used by: app/api.py, app/models/house.py, app/models/property_assignment.py, app/models/user.py, app/routers/houses.py, app/routers/invoices.py, app/routers/payments.py, app/routers/properties.py, app/routers/tenants.py, app/services/access_control.py, app/services/archive_service.py, app/services/invoice_service.py, app/services/maintenance_service.py, app/services/property_assignment_service.py, tests/routers/test_properties.py, tests/routers/test_tenants.py, tests/test_base.py
  class Property(PropertyBase) [TABLE] L11
## app/models/property_assignment.py (34 lines)
  imports: app/models/property.py, app/models/user.py, app/schemas/property_assignment.py
  used by: app/services/access_control.py, app/services/property_assignment_service.py
  class PropertyAssignment(PropertyAssignmentBase) [TABLE] L11
## app/models/role.py (8 lines)
  used by: app/core/database.py, tests/conftest.py
  class Role(SQLModel) [TABLE] L5
## app/models/tenant.py (19 lines)
  imports: app/models/tenant_unit.py, app/schemas/tenant.py
  used by: app/models/tenant_unit.py, app/routers/broadcast.py, app/routers/payments.py, app/routers/tenants.py, app/services/archive_service.py, app/services/invoice_service.py, app/services/tenant_service.py, tests/routers/test_tenants.py
  class Tenant(TenantBase) [TABLE] L11
## app/models/tenant_unit.py (21 lines)
  imports: app/models/house.py, app/models/invoice.py, app/models/tenant.py, app/schemas/tenant_unit.py
  used by: app/models/house.py, app/models/invoice.py, app/models/tenant.py, app/routers/invoices.py, app/routers/payments.py, app/routers/tenants.py, app/services/house_service.py, app/services/invoice_service.py, app/services/maintenance_service.py, app/services/payment_service.py, app/services/reconciliation_service.py, app/services/tenant_service.py
  class TenantUnit(TenantUnitBase) [TABLE] L12
## app/models/transaction.py (15 lines)
  imports: app/models/payment.py, app/schemas/transaction.py
  used by: app/models/payment.py, app/routers/transactions.py, app/services/reconciliation_service.py
  class Transaction(TransactionBase) [TABLE] L9
## app/models/user.py (21 lines)
  imports: app/models/property.py, app/schemas/user.py
  used by: app/api.py, app/core/roles.py, app/models/property.py, app/models/property_assignment.py, app/routers/auth.py, app/routers/houses.py, app/routers/invoices.py, app/routers/maintenance_bills.py, app/routers/payments.py, app/routers/properties.py, app/routers/property_assignments.py, app/routers/reconciliation.py, app/routers/tenants.py, app/routers/transactions.py, app/services/access_control.py, app/services/archive_service.py, app/services/auth_service.py, app/services/house_service.py, app/services/maintenance_service.py, app/services/property_assignment_service.py, app/services/tenant_service.py, tests/routers/test_auth.py, tests/routers/test_properties.py, tests/routers/test_tenants.py, tests/test_base.py
  class User(UserBase) [TABLE] L11
## app/models/utility.py (15 lines)
  imports: app/models/invoice.py, app/schemas/utility.py
  used by: app/models/invoice.py, app/services/invoice_service.py
  class UtilityBill(UtilityBillBase) [TABLE] L9
