# tests
## tests/conftest.py (44 lines)
  imports: app/core/database.py, app/main.py, app/models/role.py
  def session L23
  def client L40
## tests/test_auth.py (107 lines)
  def test_login_and_current_user L6
  def test_create_property L32
  def test_create_tenant L59
## tests/test_base.py (76 lines)
  imports: app/core/security.py, app/models/property.py, app/models/user.py
  def test_landlord L8
  def test_login_success_and_failure L22
  def test_property_route_by_landlord L34
  def test_tenant_route_by_landlord L54
  def test_business_name_on_user_and_no_account L62
## tests/test_smoke.py (8 lines)
  def test_alive_returns_ok L1
  def test_protected_route_without_login_is_rejected L5
