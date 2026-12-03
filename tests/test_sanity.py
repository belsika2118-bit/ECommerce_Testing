
import pytest
from app import app, cart


@pytest.fixture
def client():
    cart.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    cart.clear()


def test_valid_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": 2
    })

    assert response.status_code == 200


def test_zero_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": 0
    })

    assert response.status_code == 400


def test_negative_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": -2
    })

    assert response.status_code == 400
