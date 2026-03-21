from flask import Flask, jsonify, request

app = Flask(__name__)

products = [
    {"id" : 1, "name" : "Ordinateur ", "price": 1700},
    {"id" : 2, "name" : "Téléphone", "price" : 350}
]


@app.route("/", methods = ["GET"])
def home() :
    return {
        "message" : "Le service product est en démarré",
        "status" : "ok"
    }


@app.route("/products", methods = ["GET"])
def get_users() : 
    return jsonify(products), 200


@app.route("/products/<int:product_id>", methods = ["GET"])
def get_product(product_id) :
    for product in products :
        if product["id"] == product_id : 
            return jsonify(product), 200
    return jsonify({"error" : "Produit non trouvé "}), 404


@app.route("/products", methods = ["POST"])
def add_user() : 
    data = request.get_json()

    if not data or "name" not in data or "price" not in data : 
        return jsonify({"error" : "Données invalides"}), 400
    
    new_user = {
        "id" : len(products) + 1,
        "name" : data["name"],
        "price" : data["price"]
    }

    products.append(new_user)
    return jsonify(new_user), 201


if __name__ == "__main__":
    app.run(port=5002, debug=True)