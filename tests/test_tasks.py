import pytest


@pytest.fixture
def project(client, auth_headers):
    resp = client.post("/api/projects", json={"name": "Test Project"}, headers=auth_headers)
    return resp.json()


def test_create_task(client, auth_headers, project):
    resp = client.post(
        f"/api/projects/{project['id']}/tasks",
        json={"title": "Task 1", "status": "TODO"},
        headers=auth_headers,
    )
    assert resp.status_code == 201
    assert resp.json()["title"] == "Task 1"
    assert resp.json()["status"] == "TODO"


def test_list_tasks(client, auth_headers, project):
    client.post(f"/api/projects/{project['id']}/tasks", json={"title": "T1", "status": "TODO"}, headers=auth_headers)
    client.post(f"/api/projects/{project['id']}/tasks", json={"title": "T2", "status": "DONE"}, headers=auth_headers)
    resp = client.get(f"/api/projects/{project['id']}/tasks", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_update_task(client, auth_headers, project):
    t = client.post(f"/api/projects/{project['id']}/tasks", json={"title": "T", "status": "TODO"}, headers=auth_headers).json()
    resp = client.put(f"/api/tasks/{t['id']}", json={"status": "IN_PROGRESS"}, headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["status"] == "IN_PROGRESS"


def test_delete_task(client, auth_headers, project):
    t = client.post(f"/api/projects/{project['id']}/tasks", json={"title": "T", "status": "TODO"}, headers=auth_headers).json()
    resp = client.delete(f"/api/tasks/{t['id']}", headers=auth_headers)
    assert resp.status_code == 204


def test_task_forbidden_for_non_owner(client, auth_headers, project):
    client.post("/api/auth/register", json={"email": "other@test.com", "password": "pass"})
    r = client.post("/api/auth/login", json={"email": "other@test.com", "password": "pass"})
    h2 = {"Authorization": f"Bearer {r.json()['access_token']}"}
    resp = client.post(
        f"/api/projects/{project['id']}/tasks",
        json={"title": "Inject", "status": "TODO"},
        headers=h2,
    )
    assert resp.status_code == 403
