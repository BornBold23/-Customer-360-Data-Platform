import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

try:
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    ) as connection:

        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS customer_events (
                    event_time TIMESTAMPTZ,
                    event_type TEXT,
                    product_id BIGINT,
                    category_id BIGINT,
                    category_code TEXT,
                    brand TEXT,
                    price DOUBLE PRECISION,
                    user_id BIGINT,
                    user_session TEXT
                );
            """)

        print("Table customer_events created successfully!")

except Exception as error:
    print("Table creation failed:", error)
