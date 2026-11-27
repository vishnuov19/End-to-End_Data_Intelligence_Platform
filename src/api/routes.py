
from fastapi import APIRouter, Query
from sqlalchemy import text

from src.db.database import engine

router = APIRouter()


@router.get("/products")
def get_products(limit: int = Query(default=20, ge=1, le=100)):
    query = text("""
        SELECT id, title, category, price
        FROM products
        ORDER BY id
        LIMIT :limit
    """)

    with engine.connect() as connection:
        result = connection.execute(query, {"limit": limit})

        return [dict(row._mapping) for row in result]


@router.get("/analytics/categories")
def category_analytics():
    query = text("""
        SELECT
            category,
            COUNT(*) AS product_count,
            ROUND(AVG(price), 2) AS average_price
        FROM products
        GROUP BY category
        ORDER BY product_count DESC
    """)

    with engine.connect() as connection:
        result = connection.execute(query)

        return [dict(row._mapping) for row in result]


@router.get("/analytics/summary")
def analytics_summary():
    query = text("""
        SELECT
            COUNT(*) AS total_products,
            COUNT(DISTINCT category) AS total_categories,
            ROUND(AVG(price), 2) AS average_price,
            MAX(price) AS maximum_price
        FROM products
    """)

    with engine.connect() as connection:
        return dict(connection.execute(query).mappings().one())
