# app/schemas
## app/schemas/broadcast.py (13 lines)
  used by: app/routers/broadcast.py
  class MessageType(str, Enum) L6
  class BroadcastBase(SQLModel) L10
## app/schemas/house.py (22 lines)
  imports: app/schemas/tenant_unit.py
  used by: app/models/house.py, app/routers/houses.py, app/services/house_service.py
  class HouseStatus(str, Enum) L8
  class HouseBase(SQLModel) L13
  class HouseRead(HouseBase) L20
## app/schemas/invoice.py (31 lines)
  imports: app/schemas/tenant_unit.py, app/schemas/utility.py
  used by: app/models/invoice.py, app/routers/invoices.py, app/services/invoice_service.py
  class InvoiceStatus(str, Enum) L10
  class InvoiceBase(SQLModel) L14
  class InvoiceGenerationRequest(SQLModel) L23
  class InvoiceRead(InvoiceBase) L26
## app/schemas/maintenance_bill.py (37 lines)
  imports: app/models/house.py
  used by: app/models/maintenance_bill.py, app/routers/maintenance_bills.py, app/services/maintenance_service.py
  class MaintenanceStatus(str, Enum) L9
  class MaintenanceBillBase(SQLModel) L14
  class MaintenanceBillRead(MaintenanceBillBase) L26
  class EditMaintenanceStatus(SQLModel) L32
  class MaintenanceBillUpdate(SQLModel) L35
## app/schemas/payment.py (49 lines)
  imports: app/models/payment.py
  used by: app/routers/payments.py, app/services/payment_service.py, app/services/reconciliation_service.py
  class PaymentBase(BaseModel) L8
  class PaymentEditSchema(BaseModel) L16
  class PaymentResponse(BaseModel) L23
  class PropertyPaymentSummary(BaseModel) L36
  class LandlordDashboardSummary(BaseModel) L45
## app/schemas/property.py (5 lines)
  used by: app/models/property.py, app/routers/properties.py
  class PropertyBase(SQLModel) L3
## app/schemas/property_assignment.py (26 lines)
  used by: app/models/property_assignment.py, app/routers/property_assignments.py
  class PropertyAssignmentBase(SQLModel) L5
  class PropertyAssignmentCreate(SQLModel) L9
  class PropertyAssignmentCreateByEmail(SQLModel) L13
  class PropertyAssignmentRead(PropertyAssignmentBase) L21
## app/schemas/tenant.py (35 lines)
  imports: app/schemas/tenant_unit.py, app/schemas/user.py
  used by: app/models/tenant.py, app/routers/tenants.py, app/services/invoice_service.py, app/services/tenant_service.py
  class TenantStatus(str, Enum) L10
  class TenantBase(UserBase) L15
  class TenantRead(TenantBase) L20
  class TenantPrint(TenantBase) L25
  class TenantCreate(TenantBase) L32
## app/schemas/tenant_unit.py (14 lines)
  used by: app/models/tenant_unit.py, app/schemas/house.py, app/schemas/invoice.py, app/schemas/tenant.py
  class TenantUnitBase(SQLModel) L6
  class TenantUnitRead(TenantUnitBase) L12
## app/schemas/token.py (10 lines)
  used by: app/services/auth_service.py
  class Token(SQLModel) L4
  class TokenData(SQLModel) L8
## app/schemas/transaction.py (36 lines)
  used by: app/models/transaction.py, app/routers/transactions.py, app/services/reconciliation_service.py
  class TransactionStatus(str, Enum) L6
  class TransactionSource(str, Enum) L11
  class TransactionBase(SQLModel) L16
## app/schemas/user.py (60 lines)
  used by: app/models/user.py, app/routers/auth.py, app/routers/tokens.py, app/schemas/tenant.py, app/services/auth_service.py
  class UserBase(SQLModel) L5
  class UserCreate(UserBase) L12
  class CaretakerCreate(SQLModel) L15
  class CaretakerUpdate(SQLModel) L21
  class PropertyManagerCreate(SQLModel) L27
  class PropertyManagerUpdate(SQLModel) L33
  class LoginRequest(SQLModel) L39
  class UserPublic(UserBase) L43
  class PasswordChange(SQLModel) L48
  class RequestResetPassword(SQLModel) L54
  class ResetPassword(SQLModel) L57
## app/schemas/utility.py (17 lines)
  used by: app/models/utility.py, app/schemas/invoice.py, app/services/invoice_service.py
  class BillType(str, Enum) L6
  class UtilityBillBase(SQLModel) L11
  class UtilityBillRead(UtilityBillBase) L16
