import pytest


def test_get_todo(api_client, base_url):
    resp = api_client.get(f"{base_url}/todos/1", timeout=10)
    assert resp.status_code == 200
    assert resp.json()["id"] == 1
    assert resp.json()["completed"] is False


@pytest.mark.parametrize("todo_id", [1, 2, 3])
def test_get_todos_param(api_client, base_url, todo_id):
    resp = api_client.get(f"{base_url}/todos/{todo_id}", timeout=10)
    assert resp.status_code == 200
    assert resp.json()["id"] == todo_id


def test_create_post(api_client, base_url):
    payload = {"title": "learn pytest", "body": "api test", "userId": 1}
    resp = api_client.post(f"{base_url}/posts", json=payload, timeout=10)
    assert resp.status_code == 201
    assert resp.json()["title"] == "learn pytest"


def test_get_todo_not_found(api_client, base_url):
    resp = api_client.get(f"{base_url}/todos/999999", timeout=10)
    assert resp.status_code == 404

def test_get_todo_4(api_client, base_url, timeout):
    resp = api_client.get(f"{base_url}/todos/4", timeout=timeout)
    assert resp.status_code == 200
    assert resp.json()["id"] == 4