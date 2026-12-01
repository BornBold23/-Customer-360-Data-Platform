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

            print("Connected to database:", connection.info.dbname)

            cursor.execute("""
                DROP TABLE IF EXISTS customer_360_summary;

                CREATE TABLE customer_360_summary AS
                SELECT
                    user_id,

                    COUNT(*) FILTER (
                        WHERE event_type = 'view'
                    ) AS total_views,

                    COUNT(*) FILTER (
                        WHERE event_type = 'cart'
                    ) AS total_cart_additions,

                    COUNT(*) FILTER (
                        WHERE event_type = 'purchase'
                    ) AS total_purchases,

                    ROUND(
                        SUM(price) FILTER (
                            WHERE event_type = 'purchase'
                        )::NUMERIC, 2
                    ) AS total_spent,

                    ROUND(
                        AVG(price) FILTER (
                            WHERE event_type = 'purchase'
                        )::NUMERIC, 2
                    ) AS average_purchase_value,

                    COUNT(DISTINCT DATE(event_time)) AS active_days,

                    MAX(event_time) AS last_activity,

                    CASE
                        WHEN SUM(price) FILTER (
                            WHERE event_type = 'purchase'
                        ) > 500 THEN 'High Value'

                        WHEN SUM(price) FILTER (
                            WHERE event_type = 'purchase'
                        ) >= 100 THEN 'Medium Value'

                        ELSE 'Low Value'
                    END AS customer_segment,

                    CASE
                        WHEN COUNT(*) FILTER (
                            WHERE event_type = 'purchase'
                        ) >= 10 THEN 'Frequent Buyer'

                        WHEN COUNT(*) FILTER (
                            WHERE event_type = 'purchase'
                        ) >= 3 THEN 'Regular Buyer'

                        WHEN COUNT(*) FILTER (
                            WHERE event_type = 'purchase'
                        ) >= 1 THEN 'Occasional Buyer'

                        ELSE 'Non-Purchaser'
                    END AS purchase_frequency

                FROM customer_events
                GROUP BY user_id;
            """)

            cursor.execute("""
                SELECT COUNT(*)
                FROM customer_360_summary;
            """)

            total_customers = cursor.fetchone()[0]

            print("Customer 360 Summary created successfully!")
            print("Total customer profiles:", total_customers)

except Exception as error:
    print("Summary creation failed:", error)