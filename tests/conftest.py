import importlib
import os
import pkgutil
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

from app.core.database import get_session, seed_roles
from app.main import app as fastapi_app

# Load all models so create_all sees them
import app.models as models_pkg
for m in pkgutil.iter_modules(models_pkg.__path__):
    importlib.import_module(f"app.models.{m.name}")

@pytest.fixture(scope="session")
def db_engine(request):
    """Provide a PostgreSQL engine via pytest‑postgresql if available, otherwise fallback to in‑memory SQLite."""
    try:
        pg = request.getfixturevalue("postgresql")
        db_url = pg.dsn()
    except Exception:
        db_url = "sqlite://"
    engine_kwargs = {"echo": False}
    if db_url.startswith("sqlite"):
        engine_kwargs["connect_args"] = {"check_same_thread": False}
        engine_kwargs["poolclass"] = StaticPool
    engine = create_engine(db_url, **engine_kwargs)
    # Create tables and seed roles
    SQLModel.metadata.create_all(engine)
    seed_roles()
    return engine

@pytest.fixture
def session(db_engine):
    with Session(db_engine) as s:
        yield s

@pytest.fixture
def client(session):
    fastapi_app.dependency_overrides[get_session] = lambda: session
    yield TestClient(fastapi_app)
    fastapi_app.dependency_overrides.clear()
