import os
import polars as pl
import psycopg
from dotenv import load_dotenv

load_dotenv()

CLEANED_FILE = "data/processed/cleaned_events.csv"


def test_cleaned_file_exists():
    assert os.path.exists(CLEANED_FILE)


def test_no_negative_prices():
    df = pl.scan_csv(CLEANED_FILE)

    negative_prices = (
        df.filter(pl.col("price") < 0)
        .select(pl.len())
        .collect()
        .item()
    )

    assert negative_prices == 0


def test_no_missing_required_values():
    df = pl.scan_csv(CLEANED_FILE)

    result = df.select([
        pl.col("brand").null_count().alias("brand_nulls"),
        pl.col("category_code").null_count().alias("category_nulls"),
        pl.col("user_session").null_count().alias("session_nulls")
    ]).collect()

    assert result["brand_nulls"][0] == 0
    assert result["category_nulls"][0] == 0
    assert result["session_nulls"][0] == 0


def test_database_counts():
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    ) as connection:

        with connection.cursor() as cursor:

            cursor.execute("SELECT COUNT(*) FROM customer_events")
            event_count = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM customer_360_summary")
            customer_count = cursor.fetchone()[0]

    assert event_count == 3889108
    assert customer_count == 399664


if __name__ == "__main__":
    test_cleaned_file_exists()
    test_no_negative_prices()
    test_no_missing_required_values()
    test_database_counts()

    print("\nAll pipeline validation tests passed!")