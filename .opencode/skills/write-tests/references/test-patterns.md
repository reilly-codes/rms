# Test setup for this repo (tested on the repo, 2 smoke tests pass)
`tests/conftest.py` and `tests/test_smoke.py` already exist. Copy their style.

Fixtures:
- `client`: FastAPI TestClient, uses an in-memory SQLite database.
- `session`: a database session in the same in-memory database.

Facts you must know:
- The app reads DATABASE_URL and MAIL_* at import time. conftest sets test values before importing the app.
- Never write `import app.models.x` in tests. It hides the FastAPI `app` name. Use `from app.models.x import Y`.
- Roles are rows in the `role` table. Create them in a fixture (ids and names are in `seed_roles` in app/core/database.py).
- To act as a user: create the user, log in through the login route, send the token. Or override `get_current_active_user` in `app.dependency_overrides`.
- If a feature needs PostgreSQL only (JSON, arrays, row locking), use a test PostgreSQL and say so.

Install: `pip install pytest pytest-cov httpx`
