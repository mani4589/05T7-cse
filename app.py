
from flask import Flask, jsonify, redirect, url_for

import os

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 35}
]

cart = []
orders = []


# Homepage
@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Online Grocery Delivery</title>
    </head>
    <body style="font-family: Arial; text-align:center;">
        <h1>ONLINE GROCERY DELIVERY</h1>
        <h2>Welcome to Grocery Store</h2>
        <p>Python Flask Cloud Application</p>

        <a href="/products">View Products</a><br><br>
        <a href="/cart/add/1">Add Rice to Cart</a><br><br>
        <a href="/cart">View Cart</a><br><br>
        <a href="/orders" >Place Order</a>
    </body>
    </html>
    """


# View products
@app.route("/products")
def view_products():
    return jsonify(products)


# Add product to cart
@app.route("/cart/add/<int:product_id>", methods=["GET"])
def add_cart(product_id):
    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"message": "Product not found"}), 404

    cart.append(product)

    return jsonify({
        "message": product["name"] + " added to cart",
        "cart": cart
    })


# View cart
@app.route("/cart")
def view_cart():
    total = sum(item["price"] for item in cart)

    return jsonify({
        "cart": cart,
        "total": total
    })


# Place order
@app.route("/orders", methods=["GET", "POST"])
def place_order():
    if not cart:
        return jsonify({"message": "Cart is empty"})

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "items": cart.copy(),
        "total": total,
        "status": "Order confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order)


# View orders
@app.route("/all-orders")
def view_orders():
    return jsonify(orders)


# Health check
@app.route("/health")
def health():
    return jsonify({"status": "Application running successfully"})


# Run application
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
