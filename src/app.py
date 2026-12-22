from flask import Flask, jsonify, request

from src.db import connect, search_products
from src.orders import order_total

app = Flask(__name__)


@app.get("/products")
def products():
    rows = search_products(connect(), request.args.get("q", ""))
    return jsonify([{"name": n, "price": p} for n, p in rows])


@app.post("/total")
def total():
    body = request.get_json()
    return jsonify(total=order_total(body["items"], body.get("discount", 0)))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
