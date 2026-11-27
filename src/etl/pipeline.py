
from src.db.database import engine
import logging
from pathlib import Path

import pandas as pd
import requests

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_FILE = DATA_DIR / "raw_products.json"
CLEAN_FILE = DATA_DIR / "clean_products.csv"

API_URL = "https://dummyjson.com/products"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)



def extract_data():
    """Fetch all products using API pagination."""
    logger.info("Starting data extraction")

    products = []
    skip = 0
    limit = 30

    while True:
        response = requests.get(
            API_URL,
            params={"limit": limit, "skip": skip},
            timeout=30,
        )
        response.raise_for_status()

        payload = response.json()
        batch = payload["products"]

        products.extend(batch)
        logger.info("Fetched %s products so far", len(products))

        skip += len(batch)

        if not batch or skip >= payload["total"]:
            break

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(products).to_json(
        RAW_FILE, orient="records", indent=2
    )

    logger.info("Extracted %s products in total", len(products))
    return products



def transform_data(products):
    """Clean and validate product records."""
    df = pd.DataFrame(products)

    required_columns = ["id", "title", "category", "price"]
    df = df[required_columns].copy()

    df["title"] = df["title"].astype("string").str.strip()
    df["category"] = df["category"].astype("string").str.strip()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Reject records with missing required fields or invalid prices
    valid = (
        df["id"].notna()
        & df["title"].notna()
        & df["title"].ne("")
        & df["category"].notna()
        & df["category"].ne("")
        & df["price"].notna()
        & df["price"].ge(0)
    )

    rejected_count = int((~valid).sum())
    df = df.loc[valid].drop_duplicates(subset=["id"], keep="first")

    df["id"] = df["id"].astype("int64")
    df["price"] = df["price"].astype("float64")

    logger.info(
        "Validated %s records; rejected %s invalid records",
        len(df),
        rejected_count,
    )

    return df



def load_data(df):
    """Load cleaned data into CSV and MySQL."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Save CSV
    df.to_csv(CLEAN_FILE, index=False)
    logger.info("Saved %s records to CSV", len(df))

    # Load into MySQL
    df.to_sql(
        name="products",
        con=engine,
        if_exists="replace",
        index=False,
    )

    logger.info("Loaded %s records into MySQL", len(df))



def run_pipeline():
    products = extract_data()
    clean_df = transform_data(products)
    load_data(clean_df)

    return clean_df


if __name__ == "__main__":
    result = run_pipeline()
    print(result.head())
    print(f"\nTotal clean records: {len(result)}")
