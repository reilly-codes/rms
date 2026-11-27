import pytest
from uuid import uuid4

from app.core.security import get_password_hash
from app.models.user import User
from sqlmodel import select


def test_phone_must_be_kenyan_and_unique(client, session):
    hashed = get_password_hash("pass123")

    # create first user with valid Kenyan number
    u1 = User(
        id=uuid4(),
        name="First",
        email="first@example.com",
        tel="+254712345678",
        role_id=1,
        hashed_password=hashed,
    )
    session.add(u1)
    session.commit()

    # attempting duplicate phone must fail
    u2 = User(
        id=uuid4(),
        name="Dup",
        email="dup@example.com",
        tel="+254712345678",
        role_id=1,
        hashed_password=hashed,
    )
    session.add(u2)
    with pytest.raises(Exception):  # unique violation under the hood
        session.commit()
    session.rollback()


def test_non_kenyan_phone_rejected(client, session):
    # wrong prefix -> validation error
    with pytest.raises(ValueError, match="phone"):
        User(
            id=uuid4(),
            name="Foreign",
            email="foreign@example.com",
            tel="0712345678",  # missing +254
            role_id=1,
            hashed_password=get_password_hash("pass"),
        )


def test_set_password_after_reset_workflow(client, session):
    from app.models.password_token import PasswordToken

    hashed = get_password_hash("old")
    user = User(
        id=uuid4(),
        name="Reset Tester",
        email="reset@example.com",
        tel="+254712345676",
        role_id=1,
        hashed_password=hashed,
    )
    session.add(user)
    session.commit()

    # generate reset token
    from app.core.security import create_reset_token
    reset_tok = create_reset_token(str(user.id))

    # set new password via endpoint
    new_hashed = get_password_hash("newsecret")
    patched = PasswordToken(token=reset_tok, user_id=user.id, consumed_at=None)
    session.add(patched)
    session.commit()

    # PATCH /users/{id}/password
    resp = client.patch(
        f"/users/{user.id}/password",
        json={"token": reset_tok, "new_password": "newsecret"},
    )
    assert resp.status_code == 200
    session.refresh(user)
    assert user.hashed_password != hashed


def test_user_login_lockout_after_failures(client, session):
    from app.models.user import User

    user = User(
        id=uuid4(),
        name="Lockout",
        email="lock@example.com",
        tel="+254712345675",
        role_id=1,
        hashed_password=get_password_hash("secret"),
        login_attempts=0,
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # attempt bad password multiple times -> lock
    for _ in range(5):
        client.post("/token/", json={"email": "lock@example.com", "password": "wrong"})
    session.refresh(user)
    assert user.login_attempts >= 5

    # locked user cannot login
    resp = client.post("/token/", json={"email": "lock@example.com", "password": "secret"})
    assert resp.status_code == 403  # forbidden due to lock


def test_list_properties_hides_archived_after_t06(client, session):
    from app.models.user import User
    from app.models.property import Property

    user = User(
        id=uuid4(),
        name="Archive Tester",
        email="arch@example.com",
        tel="+254712345674",
        role_id=1,
        hashed_password=get_password_hash("secret"),
    )
    session.add(user)
    session.commit()

    prop1 = Property(id=uuid4(), name="Active", address="Street", landlord_id=user.id)
    prop2 = Property(id=uuid4(), name="Archived", address="Street2", landlord_id=user.id, is_archived=True, archived_at=session.get_bind().execute("select now()").scalar())
    session.add_all([prop1, prop2])
    session.commit()

    client.post("/token/", json={"email": "arch@example.com", "password": "secret"})
    resp = client.get("/properties/")
    data = resp.json()
    names = {p["name"] for p in data}
    assert "Active" in names
    assert "Archived" not in names