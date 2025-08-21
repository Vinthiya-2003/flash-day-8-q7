from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Dummy product data
products = [
    {"id": 1, "name": "Laptop", "price": 600},
    {"id": 2, "name": "Headphones", "price": 50},
    {"id": 3, "name": "Smartphone", "price": 300},
    {"id": 4, "name": "Keyboard", "price": 30},
    {"id": 5, "name": "Monitor", "price": 200},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/products")
def get_products():
    query = request.args.get("q", "").lower()
    filtered = [p for p in products if query in p["name"].lower()]
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=True)
