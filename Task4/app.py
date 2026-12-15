from flask import Flask, request, jsonify

app = Flask(__name__)

# Dictionary to store users
users = {
    1: {"name": "Ashna", "email": "ashna@gmail.com"},
    2: {"name": "Riya", "email": "riya@gmail.com"}
}


# Home route
@app.route("/")
def home():
    return "User API is running!"


# Get all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)


# Get one user by id
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    if user_id in users:
        return jsonify(users[user_id])
    else:
        return jsonify({"message": "User not found"}), 404


# Add a new user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    new_id = len(users) + 1
    users[new_id] = {
        "name": data["name"],
        "email": data["email"]
    }
    return jsonify({"message": "User added", "id": new_id}), 201


# Update user details
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id in users:
        data = request.json
        users[user_id]["name"] = data["name"]
        users[user_id]["email"] = data["email"]
        return jsonify({"message": "User updated"})
    else:
        return jsonify({"message": "User not found"}), 404


# Delete a user
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({"message": "User deleted"})
    else:
        return jsonify({"message": "User not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)