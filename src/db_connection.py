import os
import psycopg
from dotenv import load_dotenv

# Load database credentials from .env
load_dotenv()

try:
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    print("PostgreSQL connection successful!")

    cursor = connection.cursor()
    cursor.execute("SELECT version();")

    result = cursor.fetchone()
    print("Database version:", result[0])

    cursor.close()
    connection.close()

    print("Database connection closed.")

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)
