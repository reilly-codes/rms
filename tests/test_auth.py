# tests/test_auth.py
import pytest
from fastapi import status


def test_login_and_current_user(client, session):
    # Create a landlord user
    user_in = {
        "name": "John Doe",
        "email": "john@example.com",
        "tel": "+254712345678",
        "password": "Password123!",
    }
    login_data = {"username": user_in["email"], "password": user_in["password"]}
    
    # Register a landlord
    resp_create = client.post("/users/create", json=user_in)
    assert resp_create.status_code == status.HTTP_201_CREATED
    
    # Login to get cookies
    resp_login = client.post("/token", data=login_data)
    assert resp_login.status_code == status.HTTP_200_OK
    assert "access_token" in resp_login.json()
    
    # Access current user endpoint
    resp_current = client.get("/users/current")
    assert resp_current.status_code == status.HTTP_200_OK
    assert resp_current.json()["email"] == user_in["email"]



def test_create_property(client, session):
    user_in = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "tel": "+254712345679",
        "password": "Password123!",
    }
    login_data = {"username": user_in["email"], "password": user_in["password"]}
    
    # Register and login
    resp_create = client.post("/users/create", json=user_in)
    assert resp_create.status_code == status.HTTP_201_CREATED
    
    resp_login = client.post("/token", data=login_data)
    assert resp_login.status_code == status.HTTP_200_OK
    
    token = resp_login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a property
    property_payload = {"name": "Alpha Apartments", "landlord_id": 1}
    resp_property = client.post("/properties/", json=property_payload, headers=headers)
    assert resp_property.status_code == status.HTTP_201_CREATED
    assert resp_property.json()["name"] == property_payload["name"]



def test_create_tenant(client, session):
    user_in = {
        "name": "Landlord Alpha",
        "email": "landlord@example.com",
        "tel": "+254712345699",
        "password": "Password123!",
    }
    login_data = {"username": user_in["email"], "password": user_in["password"]}
    
    # Register and login
    resp_create = client.post("/users/create", json=user_in)
    assert resp_create.status_code == status.HTTP_201_CREATED
    
    resp_login = client.post("/token", data=login_data)
    assert resp_login.status_code == status.HTTP_200_OK
    
    token = resp_login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a property
    property_payload = {"name": "Beta Villas", "landlord_id": 1}
    resp_property = client.post("/properties/", json=property_payload, headers=headers)
    assert resp_property.status_code == status.HTTP_201_CREATED
    property_id = resp_property.json()["id"]
    
    # Create a tenant user (Tenant role)
    tenant_in = {
        "name": "Tenant One",
        "email": "tenant@example.com",
        "tel": "+254712345680",
        "password": "Password123!",
    }
    resp_tuser = client.post("/users/create", json=tenant_in)
    assert resp_tuser.status_code == status.HTTP_201_CREATED
    tenant_user_id = resp_tuser.json()["id"]
    
    # Create a tenant associated with the property
    tenant_payload = {
      "user_id": tenant_user_id,
      "property_id": property_id,
      "unit_name": "A1",
      "rent_amount": 20000,
      "lease_start": "2025-01-01",
      "lease_end": "2025-12-31"
    }
    resp_tenant = client.post("/tenants/", json=tenant_payload, headers=headers)
    assert resp_tenant.status_code == status.HTTP_201_CREATED
    assert resp_tenant.json()["tenant_name"] == tenant_payload["user_id"]
