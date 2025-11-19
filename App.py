from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory database (list of users)
users = []

# Home Route
@app.route("/")
def home():
    return jsonify({"message": "Flask API is working!"})

# GET: Fetch all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

# POST: Add a new user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()
    
    # Simple validation
    if "id" not in data or "name" not in data:
        return jsonify({"error": "id and name are required"}), 400
    
    users.append(data)
    return jsonify({"message": "User added", "user": data}), 201

# PUT: Update user details using ID
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()
    
    for user in users:
        if user["id"] == user_id:
            user.update(data)
            return jsonify({"message": "User updated", "user": user})

    return jsonify({"error": "User not found"}), 404

# DELETE: Remove user using ID
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted"})
    
    return jsonify({"error": "User not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)