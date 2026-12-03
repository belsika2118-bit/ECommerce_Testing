# E-Commerce Testing

A small Flask-based e-commerce API used to practice smoke, sanity, regression, retesting, and exploratory testing.

## Features

- View available products
- Add products to a cart with a quantity
- View cart items and calculate the total
- Place an order and clear the cart

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Application status |
| `GET` | `/products` | List available products |
| `POST` | `/cart/add` | Add a product to the cart |
| `GET` | `/cart` | View cart items and total |
| `POST` | `/checkout` | Place the order and clear the cart |

### Add to cart example

```json
{
  "product_id": 1,
  "quantity": 2
}
```

## Requirements

- Python 3.10 or newer
- Flask
- pytest

## Installation

From the project directory:

```powershell
python -m pip install -r requirements.txt
```

## Run the application

```powershell
python app.py
```

The API runs at `http://127.0.0.1:5000` by default.

## Run tests

Run the complete test suite:

```powershell
pytest tests/ -v
```

Run one testing type at a time:

```powershell
pytest tests/test_smoke.py -v
pytest tests/test_sanity.py -v
pytest tests/test_regression.py -v
pytest tests/test_retesting.py -v
pytest tests/test_exploratory.py -v
```
