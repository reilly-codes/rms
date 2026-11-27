def test_alive_returns_ok(client):
    r = client.get("/alive")
    assert r.status_code == 200

def test_protected_route_without_login_is_rejected(client):
    r = client.get("/properties/all")
    assert r.status_code in (401, 403)
