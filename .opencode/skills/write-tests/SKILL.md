---
name: write-tests
description: Write or fix pytest tests. Use whenever code is added or changed, when asked for tests, or when coverage is below 82%.
---
# Write tests
Tools: pytest, pytest-cov, httpx. List them in requirements-dev.txt.

1. Mirror the app: `app/services/x.py` -> `tests/services/test_x.py`; routes -> `tests/routers/`.
2. Unit tests for service logic. Integration tests for routes with FastAPI `TestClient`.
3. Order of importance: money, reconciliation, permissions, auth, the rest.
4. Every route: allowed role gets success; every other role gets 403; another landlord's data is not visible.
5. Every money rule: one normal case and one edge case (zero, overpay, underpay, duplicate).
6. Name tests `test_<what>_<result>`. One assert idea per test. No mocks except email, SMS, file storage.
7. Setup already exists in tests/conftest.py. Read `references/test-patterns.md` (short) once.
8. Run only what you touched: `pytest tests/path -q -x | tail -20`.
9. Once at the end: `pytest --cov=app --cov-fail-under=82 -q | tail -25`.
10. If a test fails because the app is wrong, tell the owner. Do not bend the app to fit the test.
