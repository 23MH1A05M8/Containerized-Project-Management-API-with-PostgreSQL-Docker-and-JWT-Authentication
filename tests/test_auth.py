def test_register_success(client):
    resp = client.post("/api/auth/register", json={"email": "a@b.com", "password": "secret"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "a@b.com"
    assert "password_hash" not in data


def test_register_duplicate_email(client):
    client.post("/api/auth/register", json={"email": "a@b.com", "password": "secret"})
    resp = client.post("/api/auth/register", json={"email": "a@b.com", "password": "secret"})
    assert resp.status_code in (409, 400)


def test_login_success(client):
    client.post("/api/auth/register", json={"email": "a@b.com", "password": "secret"})
    resp = client.post("/api/auth/login", json={"email": "a@b.com", "password": "secret"})
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post("/api/auth/register", json={"email": "a@b.com", "password": "secret"})
    resp = client.post("/api/auth/login", json={"email": "a@b.com", "password": "wrong"})
    assert resp.status_code == 401


def test_protected_route_no_token(client):
    resp = client.get("/api/users/me")
    assert resp.status_code == 403


def test_get_profile(client, auth_headers):
    resp = client.get("/api/users/me", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["email"] == "user@test.com"
