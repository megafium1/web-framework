from app.app import UserStorage
def test_create_and_get_user():
    storage = UserStorage()
    uid = storage.create_user("Jan", "Kowalski")
    assert storage.get_user(uid)["name"] == "Jan" and storage.get_user(uid)["lastname"] == "Kowalski"