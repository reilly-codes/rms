import pytest
from uuid import uuid4
from app.models.user import User
from app.models.property import Property
from app.core.security import get_password_hash

@pytest.fixture
def test_landlord(session):
    user = User(
        id=uuid4(),
        name="Test Landlord",
        email="landlord@example.com",
        tel="+254700000001",
        role_id=1,
        hashed_password=get_password_hash("password123"),
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def test_login_success_and_failure(client, test_landlord):
    # Test valid credentials
    resp = client.post("/token/", json={"email": "landlord@example.com", "password": "password123"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["email"] == "landlord@example.com"
    assert "access_token" in client.cookies

    # Test invalid credentials
    bad_resp = client.post("/token/", json={"email": "landlord@example.com", "password": "wrong"})
    assert bad_resp.status_code == 401

def test_property_route_by_landlord(client, session, test_landlord):
    # Create a property belonging to landlord
    prop = Property(
        id=uuid4(),
        name="Sunny Heights",
        landlord_id=test_landlord.id,
        address="123 Nairobi St",
    )
    session.add(prop)
    session.commit()

    # Login to set cookies
    client.post("/token/", json={"email": "landlord@example.com", "password": "password123"})

    resp = client.get("/properties/all")
    assert resp.status_code == 200
    props = resp.json()
    assert len(props) == 1
    assert props[0]["name"] == "Sunny Heights"

def test_tenant_route_by_landlord(client, session, test_landlord):
    # Login to set cookies
    client.post("/token/", json={"email": "landlord@example.com", "password": "password123"})

    resp = client.get("/tenants/all")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)

def test_business_name_on_user_and_no_account(client, session):
    user = User(
        name="Business Landlord",
        email="biz@example.com",
        tel="+254700000099",
        role_id=1,
        business_name="Acme Properties",
        hashed_password=get_password_hash("password123"),
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    assert user.business_name == "Acme Properties"

