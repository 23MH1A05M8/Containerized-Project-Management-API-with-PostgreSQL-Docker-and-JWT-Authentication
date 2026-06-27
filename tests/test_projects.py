def test_create_project(client, auth_headers):
    resp = client.post("/api/projects", json={"name": "My Project"}, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "My Project"
    assert "owner_id" in data


def test_list_projects_only_own(client, auth_headers):
    client.post("/api/projects", json={"name": "P1"}, headers=auth_headers)
    # Second user
    client.post("/api/auth/register", json={"email": "other@test.com", "password": "pass"})
    resp2 = client.post("/api/auth/login", json={"email": "other@test.com", "password": "pass"})
    h2 = {"Authorization": f"Bearer {resp2.json()['access_token']}"}
    client.post("/api/projects", json={"name": "P2"}, headers=h2)

    resp = client.get("/api/projects", headers=auth_headers)
    assert resp.status_code == 200
    names = [p["name"] for p in resp.json()]
    assert "P1" in names
    assert "P2" not in names


def test_get_project_forbidden(client, auth_headers):
    # Create project as user1
    p = client.post("/api/projects", json={"name": "P1"}, headers=auth_headers).json()
    # Login as user2
    client.post("/api/auth/register", json={"email": "other@test.com", "password": "pass"})
    r = client.post("/api/auth/login", json={"email": "other@test.com", "password": "pass"})
    h2 = {"Authorization": f"Bearer {r.json()['access_token']}"}
    resp = client.get(f"/api/projects/{p['id']}", headers=h2)
    assert resp.status_code == 403


def test_update_project(client, auth_headers):
    p = client.post("/api/projects", json={"name": "Old"}, headers=auth_headers).json()
    resp = client.put(f"/api/projects/{p['id']}", json={"name": "New"}, headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["name"] == "New"


def test_delete_project(client, auth_headers):
    p = client.post("/api/projects", json={"name": "ToDelete"}, headers=auth_headers).json()
    resp = client.delete(f"/api/projects/{p['id']}", headers=auth_headers)
    assert resp.status_code == 204
