from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "Welcome to Flask REST API",
        "endpoints": [
            "/users",
            "/users/<id>"
        ]
    }


# Sample Data
users = [
    {"id": 1, "name": "Himanshu", "age": 23},
    {"id": 2, "name": "Rahul", "age": 24}
]

# -----------------------
# GET All Users
# -----------------------
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

# -----------------------
# GET Single User
# -----------------------
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return jsonify(user)
    return jsonify({"message": "User not found"}), 404

# -----------------------
# POST Create User
# -----------------------
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    new_user = {
        "id": len(users) + 1,
        "name": data["name"],
        "age": data["age"]
    }

    users.append(new_user)

    return jsonify({
        "message": "User created successfully",
        "user": new_user
    }), 201

# -----------------------
# PUT Update User
# -----------------------
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    data = request.get_json()

    for user in users:
        if user["id"] == user_id:
            user["name"] = data["name"]
            user["age"] = data["age"]

            return jsonify({
                "message": "User updated successfully",
                "user": user
            })

    return jsonify({"message": "User not found"}), 404

# -----------------------
# DELETE User
# -----------------------
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):

    for user in users:
        if user["id"] == user_id:
            users.remove(user)

            return jsonify({
                "message": "User deleted successfully"
            })

    return jsonify({"message": "User not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)