from flask import Flask, jsonify, request

import requests

app = Flask(__name__)

orders = []

USER_SERVICE_URL = "http://127.0.0.1:5001/users"
PRODUCT_SERVICE_URL = "http://127.0.0.1:5002/products"

@app.route("/", methods = ["GET"])
def home() :
    return {
        "message" : "Le service orders est en démarré",
        "status" : "ok"
    }


@app.route("/orders", methods = ["GET"])
def get_orders() :
    return jsonify(orders), 200

@app.route("/orders", methods = ["POST"])
def add_order() :
    data = request.get_json()

    if not data or "user_id" not in data or "product_id" not in data or "quantity" not in data: 
        return jsonify({"error": "Données invalides"}), 400
    
    user_id = data["user_id"]
    product_id = data["product_id"]
    quantity = data["quantity"]

    try : 
        user_response = requests.get(f"{USER_SERVICE_URL}/{user_id}")
        if user_response.status_code != 200 :
            return jsonify({"error": "Utilisateur non trouvé"}), 404
        
        product_response = requests.get(f"{PRODUCT_SERVICE_URL}/{product_id}")
        if product_response.status_code != 200 :
            return jsonify({"error" : "Produit non trouvé"}), 404
        
    except requests.exceptions.RequestException : 
        return jsonify({"error": "Impossible de conacter les autres microservices"}), 500
    
    new_order = {
        "id" : len(orders) + 1,
        "user_id" : user_id,
        "product_id" : product_id,
        "quantity" : quantity
    }

    orders.append(new_order)
    return jsonify(new_order), 201

if __name__ == "__main__":
    app.run(port=5003, debug=True)


