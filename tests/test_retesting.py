
import pytest
from app import app, cart


@pytest.fixture
def client():
    cart.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    cart.clear()


# Previously failed test case
def test_retest_negative_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": -5
    })

    assert response.status_code == 400


# Previously failed test case
def test_retest_zero_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 2,
        "quantity": 0
    })

    assert response.status_code == 400


# Verify normal functionality after the fix
def test_retest_valid_quantity(client):
    response = client.post("/cart/add", json={
        "product_id": 1,
        "quantity": 1
    })

    assert response.status_code == 200
