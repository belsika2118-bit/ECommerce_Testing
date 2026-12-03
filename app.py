from flask import Flask, request, jsonify

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mobile", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 2000}
]

cart = []


@app.route("/")
def home():
    return jsonify({"message": "E-Commerce Application Running"})


@app.route("/products")
def get_products():
    return jsonify(products)


@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    data = request.get_json(silent=True) or {}

    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    if not isinstance(product_id, int) or not isinstance(quantity, int):
        return jsonify({"error": "Invalid input"}), 400

    if quantity <= 0:
        return jsonify({"error": "Invalid quantity"}), 400

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    cart.append({
        "product": product["name"],
        "quantity": quantity,
        "price": product["price"]
    })

    return jsonify({"message": "Product added successfully"}), 200


@app.route("/cart")
def view_cart():
    total = sum(
        item["price"] * item["quantity"]
        for item in cart
    )

    return jsonify({
        "items": cart,
        "total": total
    })


@app.route("/checkout", methods=["POST"])
def checkout():
    if not cart:
        return jsonify({"error": "Cart is empty"}), 400

    cart.clear()

    return jsonify({
        "message": "Order placed successfully"
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
