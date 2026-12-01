import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

CSV_FILE = "data/processed/cleaned_events.csv"

try:
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    ) as connection:

        with connection.cursor() as cursor:

            print("Connected to:", connection.info.dbname)

            # Clear old records
            cursor.execute("TRUNCATE TABLE customer_events;")
            print("Old records cleared.")

            # Load corrected CSV
            with open(CSV_FILE, "r", encoding="utf-8") as file:
                with cursor.copy("""
                    COPY customer_events (
                        event_time, event_type, product_id,
                        category_id, category_code, brand,
                        price, user_id, user_session
                    )
                    FROM STDIN
                    WITH (FORMAT CSV, HEADER TRUE)
                """) as copy:

                    while data := file.read(1024 * 1024):
                        copy.write(data)

        print("Data loaded successfully!")

except Exception as error:
    print("Data loading failed:", error)
