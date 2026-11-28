def test_list_properties_200(client, session):
    # Seed a user and a property
    from app.models.user import User
    from app.models.property import Property
    from app.core.security import pwd_context

    hashed = pwd_context.hash("secret")
    user = User(
        id="77777777-7777-7777-7777-777777777777",
        name="Test Owner", email="propowner@example.com", tel="+254712345680", role_id=1,
        hashed_password=hashed,
        landlord_id="77777777-7777-7777-7777-777777777777"
    )
    prop = Property(
        id="88888888-8888-8888-8888-888888888888",
        name="Test House", address="123 Kibera", landlord_id=user.id
    )
    session.add(user)
    session.add(prop)
    session.commit()

    # Authenticate landlord
    login_resp = client.post(
        "/token/",
        data={"username": user.email, "password": "secret"},
        headers={"content-type": "application/x-www-form-urlencoded"},
    )
    assert login_resp.status_code == 200
    response = client.get("/properties/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    # At least the seeded property
    assert len(data) >= 1
