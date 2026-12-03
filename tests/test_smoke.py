
import pytest
from app import app, cart


@pytest.fixture
def client():
    cart.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    cart.clear()


def test_application_launch(client):
    response = client.get("/")
    assert response.status_code == 200


def test_product_page_load(client):
    response = client.get("/products")
    assert response.status_code == 200


def test_cart_page_load(client):
    response = client.get("/cart")
    assert response.status_code == 200


def test_checkout_endpoint(client):
    response = client.post("/checkout")
    assert response.status_code == 400
    assert response.get_json()["error"] == "Cart is empty"
