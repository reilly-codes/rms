# tests/routers
## tests/routers/test_auth.py (45 lines)
  imports: app/core/security.py, app/models/user.py
  def test_login_success L4
  def test_login_failure_wrong_password L27
## tests/routers/test_properties.py (28 lines)
  imports: app/core/security.py, app/models/property.py, app/models/user.py
  def test_list_properties_200 L1
## tests/routers/test_tenants.py (49 lines)
  imports: app/core/security.py, app/models/house.py, app/models/property.py, app/models/tenant.py, app/models/user.py
  def test_list_tenants_by_property_200 L1
