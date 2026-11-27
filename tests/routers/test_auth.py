from fastapi.testclient import TestClient


def test_login_success(client, session):
    # Seed a user with correct and hashed password
    from app.models.user import User
    from app.core.security import pwd_context
    
    hashed = pwd_context.hash("secret")
    user = User(
        name="Test Owner", email="owner@example.com", tel="+254712345678", role_id=1,
        hashed_password=hashed
    )
    session.add(user)
    session.commit()

    response = client.post(
        "/token/",
        json={"email": "owner@example.com", "password": "secret"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["email"] == "owner@example.com"


def test_login_failure_wrong_password(client, session):
    from app.models.user import User
    from app.core.security import pwd_context
    
    hashed = pwd_context.hash("secret")
    user = User(
        name="Test Owner", email="owner2@example.com", tel="+254712345679", role_id=1,
        hashed_password=hashed
    )
    session.add(user)
    session.commit()

    response = client.post(
        "/token/",
        json={"email": "owner2@example.com", "password": "wrong"},
    )
    assert response.status_code == 401
    assert "Incorrect Login details" in response.text
