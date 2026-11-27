from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_get_products():
    response = client.get("/products?limit=5")

    assert response.status_code == 200
    assert len(response.json()) == 5
    assert "title" in response.json()[0]


def test_analytics_summary():
    response = client.get("/analytics/summary")

    assert response.status_code == 200

    data = response.json()

    assert "total_products" in data
    assert "total_categories" in data
    assert "average_price" in data
    assert "maximum_price" in data


def test_analytics_categories():
    response = client.get("/analytics/categories")

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0
    assert "category" in data[0]
    assert "product_count" in data[0]
    assert "average_price" in data[0]