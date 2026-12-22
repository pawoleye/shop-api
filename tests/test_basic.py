from src.app import app
from src.orders import order_total


def test_order_total():
    assert order_total([{"price": 10, "quantity": 2}], 10) == 18


def test_search():
    res = app.test_client().get("/products?q=mouse")
    assert res.get_json() == [{"name": "mouse", "price": 19.99}]
