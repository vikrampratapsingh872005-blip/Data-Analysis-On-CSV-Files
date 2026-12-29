from flask import Flask, request, jsonify

app = Flask(__name__)

users = {}
next_id = 1


@app.route("/")
def home():
    return jsonify({"message": "User API is running"})


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(list(users.values()))


@app.route("/users", methods=["POST"])
def add_user():
    global next_id

    data = request.get_json()

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Name and email required"}), 400

    user = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"]
    }

    users[next_id] = user
    next_id += 1

    return jsonify(user), 201


@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json()

    users[user_id].update(data)

    return jsonify(users[user_id]), 200


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    deleted = users.pop(user_id)

    return jsonify({"message": "User deleted", "user": deleted})


if __name__ == "__main__":
    app.run(debug=True)