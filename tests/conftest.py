import importlib
import os
import pkgutil

for k, v in {"DATABASE_URL": "sqlite://", "MAIL_USERNAME": "t", "MAIL_PASSWORD": "t",
             "MAIL_SERVER": "localhost", "MAIL_FROM": "t@example.com", "SECRET_KEY": "test-secret"}.items():
    os.environ.setdefault(k, v)  # app reads these at import time

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

import app.models as models_pkg
from app.core.database import get_session
from app.main import app as fastapi_app

for m in pkgutil.iter_modules(models_pkg.__path__):  # load every model so create_all sees all tables
    importlib.import_module(f"app.models.{m.name}")


@pytest.fixture
def session():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        from app.models.role import Role
        roles = [
            Role(id=1, name="Landlord", description="Property owner and Admin"),
            Role(id=2, name="Caretaker", description="Manages a single property on behalf of a landlord"),
            Role(id=3, name="Tenant", description="Rents a property unit"),
            Role(id=4, name="Property Manager", description="Manages properties across one or more landlords"),
        ]
        s.add_all(roles)
        s.commit()
        yield s


@pytest.fixture
def client(session):
    fastapi_app.dependency_overrides[get_session] = lambda: session
    yield TestClient(fastapi_app)
    fastapi_app.dependency_overrides.clear()
