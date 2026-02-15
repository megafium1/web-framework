import pytest
from app.app import app

@pytest.fixture
def client():
    return app.test_client()

@pytest.fixture
def user(client):
    client.post("/users", json={"name": "Jan", "lastname": "Kowalski"})
    return 1  

def test_get_users_empty(client):
    actual = client.get("/users")
    assert actual.status_code == 200
    assert actual.get_json() == []

def test_post_users_creates_user(client):
    actual = client.post("/users", json={"name": "Jan", "lastname": "Kowalski"})
    assert actual.status_code == 201

def test_get_user_by_id(client, user):
    actual = client.get(f"/users/{user}")
    assert actual.status_code == 200
    assert actual.get_json()["name"] == "Jan"

def test_patch_user_name_only(client, user):
    actual = client.patch(f"/users/{user}", json={"name": "Adam"})
    assert actual.status_code == 204

def test_put_user_overwrite(client):
    actual = client.put("/users/5", json={"name": "Anna", "lastname": "Nowak"})
    assert actual.status_code == 204

def test_delete_user(client, user):
    actual = client.delete(f"/users/{user}")
    assert actual.status_code == 204

def test_delete_non_existing_user(client):
    actual = client.delete("/users/999")
    assert actual.status_code == 400
