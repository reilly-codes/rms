import time
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest
from freezegun import freeze_time

from app.core.security import create_access_token, create_refresh_token, get_password_hash
from app.models.user import User


def test_access_token_expiry(client, session):
    # Seed a user
    user = User(
        id=uuid4(),
        name="Token Tester",
        email="token@example.com",
        tel="+254712345679",
        role_id=1,
        hashed_password=get_password_hash("secret"),
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # generate an access token with 15-minute expiry
    token = create_access_token(str(user.id))

    # Verify using a dummy Protected endpoint
    headers = {"Authorization": f"Bearer {token}"}
    r = client.get("/properties/", headers=headers)
    assert r.status_code == 200

    with freeze_time(datetime.now(timezone.utc) + timedelta(minutes=16)):
        r2 = client.get("/properties/", headers=headers)
        assert r2.status_code == 401


def test_refresh_token_expiry_and_rotation(client, session):
    user = User(
        id=uuid4(),
        name="Refresh Token Tester",
        email="refresh@example.com",
        tel="+254712345680",
        role_id=1,
        hashed_password=get_password_hash("secret"),
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    from app.schemas.auth import TokenRefresh
    # Step 1: obtain refresh token
    login_resp = client.post(
        "/token/",
        data={"username": "refresh@example.com", "password": "secret"},
        headers={"content-type": "application/x-www-form-urlencoded"},
    )
    refresh_r = login_resp.json()
    old_refresh = refresh_r.get("refresh_token")
    assert old_refresh

    # Step 2: rotate it
    refresh_data = TokenRefresh(refresh_token=old_refresh)
    rotate_resp = client.post("/token/refresh", json=refresh_data.model_dump())
    assert rotate_resp.status_code == 200
    new_tokens = rotate_resp.json()
    new_refresh = new_tokens.get("refresh_token")
    assert new_refresh
    assert new_refresh != old_refresh

    # Step 3: old refresh token revoked
    fail_resp = client.post("/token/refresh", json=refresh_data.model_dump())
    assert fail_resp.status_code == 401


def test_revoke_refresh_token(client, session):
    user = User(
        id=uuid4(),
        name="Revoke Tester",
        email="revoke@example.com",
        tel="+254712345681",
        role_id=1,
        hashed_password=get_password_hash("secret"),
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # login once to seed refresh token
    login_resp = client.post(
        "/token/",
        data={"username": "revoke@example.com", "password": "secret"},
        headers={"content-type": "application/x-www-form-urlencoded"},
    )

    # revoke token
    revoke_resp = client.post(
        "/token/revoke",
        headers={"Authorization": f"Bearer {login_resp.json().get('access_token')}"},
    )
    assert revoke_resp.status_code == 200

    # subsequent refresh must fail
    refresh_data = {"refresh_token": login_resp.json().get("refresh_token")}
    fresp = client.post("/token/refresh", json=refresh_data)
    assert fresp.status_code == 401
