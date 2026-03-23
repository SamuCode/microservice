from flask import Flask, jsonify, request

app = Flask(__name__)

users = [
    {"id" : 1, "name" : "Samuel", "email": "samidete@example.com"},
    {"id" : 2, "name" : "Florentin", "email": "floretin@example.com"}
]


@app.route("/", methods = ["GET"])
def home() :
    return {
        "message" : "Le service user est en démarré",
        "status" : "ok"
    }


@app.route("/users", methods = ["GET"])
def get_users() : 
    return jsonify(users), 200


@app.route("/users/<int:user_id>", methods = ["GET"])
def get_user(user_id) :
    for user in users :
        if user["id"] == user_id : 
            return jsonify(user), 200
    return jsonify({"error" : "Utilisateur non trouvé "}), 404


@app.route("/users", methods = ["POST"])
def add_user() : 
    data = request.get_json()

    if not data or "name" not in data or "email" not in data : 
        return jsonify({"error" : "Données invalides"}), 400
    
    new_user = {
        "id" : len(users) + 1,
        "name" : data["name"],
        "email" : data["email"]
    }

    users.append(new_user)

    return jsonify(new_user), 201


if __name__ == "__main__":
    app.run(port=5001, debug=True)