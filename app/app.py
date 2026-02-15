from flask import Flask, jsonify, request, abort
from typing import Dict


app = Flask(__name__)

class UserStorage:
    def __init__(self):
        self.users: Dict[int, Dict[str, str]] = {} 
        self.next_id = 1

    def list_users(self) -> list:
        result = []
        for user_id, user_data in self.users.items():
            user_dict = {
                "id": user_id,
                "name": user_data["name"],
                "lastname": user_data["lastname"]
            }
            result.append(user_dict)
        return result


    def get_user(self, user_id: int)-> Dict[str, str]:
        return self.users.get(user_id)

    def create_user(self, name: str, lastname: str)-> int:
        user_id = self.next_id
        self.users[user_id] = {"name": name, "lastname": lastname}
        self.next_id += 1
        return user_id

    def update_user(self, user_id: int, name: str, lastname: str):
        self.users[user_id] = {"name": name, "lastname": lastname}

    def patch_user(self, user_id: int, data: Dict[str, str]) -> bool: 
        if user_id not in self.users:
            return False
        self.users[user_id].update(data)
        return True

    def delete_user(self, user_id: int) -> bool:
        return self.users.pop(user_id, None)

storage = UserStorage()

@app.route("/users", methods=["GET"])
def get_users() -> tuple:
    return jsonify(storage.list_users()), 200

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id) -> tuple:
    user = storage.get_user(user_id)
    if not user:
        abort(400)
    return jsonify({"id": user_id, **user}), 200

@app.route("/users", methods=["POST"])
def create_user()  -> tuple:
    data = request.get_json()
    if not data or "name" not in data or "lastname" not in data:
        abort(400)
    storage.create_user(data["name"], data["lastname"])
    return "", 201

@app.route("/users/<int:user_id>", methods=["PATCH"])
def patch_user(user_id) -> tuple:
    data = request.get_json()
    if not data or not set(data.keys()).issubset({"name", "lastname"}):
        abort(400)
    if not storage.patch_user(user_id, data):
        abort(400)
    return "", 204

@app.route("/users/<int:user_id>", methods=["PUT"])
def put_user(user_id)  -> tuple:
    data = request.get_json()
    if not data or "name" not in data or "lastname" not in data:
        abort(400)
    storage.update_user(user_id, data["name"], data["lastname"])
    return "", 204

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id) -> tuple:
    if not storage.delete_user(user_id):
        abort(400)
    return "", 204

if __name__ == "__main__":
    app.run()
