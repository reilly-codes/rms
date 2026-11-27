# app
## app/__init__.py (1 lines)
## app/api.py (64 lines)
  imports: app/core/database.py, app/models/house.py, app/models/property.py, app/models/user.py, app/routers/__init__.py, app/services/auth_service.py
  used by: app/main.py
  def get_all_landlord_units L50
  def stay_alive L63
  route GET /landlords/units/all -> get_all_landlord_units L50
  route GET /alive -> stay_alive L63
## app/main.py (50 lines)
  imports: app/api.py, app/core/config.py, app/core/database.py
  used by: tests/conftest.py
