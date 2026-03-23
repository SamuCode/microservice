from flask import Flask, jsonify, request

app = Flask(__name__)

products = [
    {"id" : 1, "name" : "Ordinateurs", "price": 1700},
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
def get_products(product_id) :
    for product in products :
        if product["id"] == product_id : 
            return jsonify(product), 200
    return jsonify({"error" : "Produit non trouvé "}), 404


@app.route("/products", methods = ["POST"])
def add_product() : 
    data = request.get_json()

    if not data or "name" not in data or "price" not in data : 
        return jsonify({"error" : "Données invalides"}), 400
    
    new_product = {
        "id" : len(products) + 1,
        "name" : data["name"],
        "price" : data["price"]
    }

    products.append(new_product)
    return jsonify(new_product), 201


if __name__ == "__main__":
    app.run(port=5002, debug=True)