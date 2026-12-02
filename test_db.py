import psycopg2
from dotenv import load_dotenv
import os

# Load database credentials
load_dotenv()

try:
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    print("Successfully connected to PostgreSQL!")
    print("Database: autoinsight_db")

    connection.close()

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)