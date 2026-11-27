# app/core
## app/core/__init__.py (5 lines)
  imports: app/core/config.py, app/core/database.py
## app/core/config.py (34 lines)
  used by: app/core/__init__.py, app/core/media.py, app/core/security.py, app/main.py, app/services/auth_service.py
  class Settings L7
## app/core/database.py (81 lines)
  imports: app/models/role.py
  used by: app/api.py, app/core/__init__.py, app/main.py, app/routers/auth.py, app/routers/broadcast.py, app/routers/houses.py, app/routers/invoices.py, app/routers/maintenance_bills.py, app/routers/payments.py, app/routers/properties.py, app/routers/property_assignments.py, app/routers/reconciliation.py, app/routers/tenants.py, app/routers/tokens.py, app/routers/transactions.py, app/services/auth_service.py, tests/conftest.py
  def create_db_and_tables L36
  def seed_roles L48
  def get_session L68
  def lifespan L77
## app/core/media.py (60 lines)
  imports: app/core/config.py
  def _ensure_dir L11
  def save_upload_file L15
  def delete_upload_file L51
## app/core/roles.py (52 lines)
  imports: app/models/user.py, app/services/auth_service.py
  used by: app/routers/houses.py, app/routers/invoices.py, app/routers/maintenance_bills.py, app/routers/payments.py, app/routers/properties.py, app/routers/property_assignments.py, app/routers/reconciliation.py, app/routers/tenants.py, app/routers/transactions.py
  class RoleChecker L14
## app/core/security.py (80 lines)
  imports: app/core/config.py
  used by: app/routers/auth.py, app/routers/tokens.py, app/services/auth_service.py, app/services/tenant_service.py, tests/routers/test_auth.py, tests/routers/test_properties.py, tests/routers/test_tenants.py, tests/test_base.py
  def verify_password L13
  def get_password_hash L16
  def _create_token L19
  def create_access_token L30
  def create_refresh_token L34
  def decode_token L38
  def set_access_cookie L52
  def set_refresh_cookie L63
  def set_auth_cookies L74
  def clear_auth_cookies L78
