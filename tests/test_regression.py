
import pytest
from app import app, cart


@pytest.fixture
def client():
    cart.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    cart.clear()


def test_products_still_available(client):
    response = client.get("/products")

    assert response.status_code == 200
    assert len(response.get_json()) == 3


def test_cart_calculation_still_works(client):
    client.post("/cart/add", json={
        "product_id": 1,
        "quantity": 2
    })

    response = client.get("/cart")

    assert response.status_code == 200
    assert response.get_json()["total"] == 100000


def test_multiple_products_in_cart(client):
    client.post("/cart/add", json={
        "product_id": 1,
        "quantity": 1
    })

    client.post("/cart/add", json={
        "product_id": 2,
        "quantity": 1
    })

    response = client.get("/cart")

    assert response.get_json()["total"] == 70000


def test_checkout_still_works(client):
    client.post("/cart/add", json={
        "product_id": 3,
        "quantity": 2
    })

    response = client.post("/checkout")

    assert response.status_code == 201
    assert response.get_json()["message"] == "Order placed successfully"

    # Verify cart is cleared after checkout
    assert client.get("/cart").get_json()["total"] == 0
