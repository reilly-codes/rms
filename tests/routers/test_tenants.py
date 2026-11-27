def test_list_tenants_by_property_200(client, session):
    # Seed a user, property, house, and tenant
    from app.models.user import User
    from app.models.property import Property
    from app.models.house import House
    from app.models.tenant import Tenant
    from app.models.tenancy import Tenancy
    from app.core.security import pwd_context

    hashed = pwd_context.hash("secret")
    user = User(
        id="99999999-9999-9999-9999-999999999999",
        name="Test Owner", email="tenantowner@example.com", tel="+254712345681", role_id=1,
        hashed_password=hashed,
        landlord_id="99999999-9999-9999-9999-999999999999"
    )
    prop = Property(
        id="aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa",
        name="Test House", address="456 Kilimani", landlord_id=user.id
    )
    house = House(
        id="bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb",
        name="Unit A", rent=20000.0, deposit=40000.0,
        property_id=prop.id, status="OCCUPIED"
    )
    tenant = Tenant(
        id="cccccccc-cccc-cccc-cccc-cccccccccccc",
        name="Tenant One", email="tenant1@example.com", tel="+254799999999",
        national_id="12345678", landlord_id=user.id
    )
    tenancy = Tenancy(
        id="dddddddd-dddd-dddd-dddd-dddddddddddd",
        tenant_id=tenant.id, hse_id=house.id, property_id=prop.id,
        rent_begin="2024-01-01T00:00:00Z", status="active"
    )

    session.add(user)
    session.add(prop)
    session.add(house)
    session.add(tenant)
    session.add(tenancy)
    session.commit()

    response = client.get(f"/tenants/?property_id={prop.id}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
