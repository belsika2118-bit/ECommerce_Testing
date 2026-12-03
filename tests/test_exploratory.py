
import pytest
from app import app, cart


@pytest.fixture
def client():
    cart.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    cart.clear()


def test_invalid_product_id(client):
    response = client.post("/cart/add", json={
        "product_id": 999,
        "quantity": 1
    })

    assert response.status_code == 404


def test_empty_request(client):
    response = client.post("/cart/add", json={})

    assert response.status_code == 400


def test_string_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": "two"
    })

    assert response.status_code == 400


def test_large_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": 1000000
    })

    # The current application accepts large positive quantities.
    assert response.status_code == 200


def test_checkout_without_products(client):
    response = client.post("/checkout")

    assert response.status_code == 400
