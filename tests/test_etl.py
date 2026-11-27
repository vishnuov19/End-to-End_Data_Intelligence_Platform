
import pandas as pd

from src.etl.pipeline import transform_data


def test_transform_removes_duplicates():
    products = [
        {"id": 1, "title": "Product A", "category": "beauty", "price": 10},
        {"id": 1, "title": "Product A", "category": "beauty", "price": 10},
        {"id": 2, "title": "Product B", "category": "beauty", "price": 20},
    ]

    result = transform_data(products)

    assert len(result) == 2
    assert result["id"].is_unique


def test_transform_removes_invalid_prices():
    products = [
        {"id": 1, "title": "Product A", "category": "beauty", "price": 10},
        {"id": 2, "title": "Product B", "category": "beauty", "price": -5},
        {"id": 3, "title": "Product C", "category": "beauty", "price": "invalid"},
    ]

    result = transform_data(products)

    assert len(result) == 1
    assert result.iloc[0]["price"] == 10


def test_transform_removes_missing_titles():
    products = [
        {"id": 1, "title": "Product A", "category": "beauty", "price": 10},
        {"id": 2, "title": None, "category": "beauty", "price": 20},
    ]

    result = transform_data(products)

    assert len(result) == 1
    assert result.iloc[0]["title"] == "Product A"


def test_transform_returns_expected_columns():
    products = [
        {"id": 1, "title": "Product A", "category": "beauty", "price": 10}
    ]

    result = transform_data(products)

    assert list(result.columns) == [
        "id", "title", "category", "price"
    ]
