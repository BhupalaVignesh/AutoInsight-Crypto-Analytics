import psycopg2
import os
from dotenv import load_dotenv

# Load database credentials
load_dotenv()


def create_table():

    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        cursor = connection.cursor()

        # Create cryptocurrency market data table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS market_data (
            id BIGSERIAL PRIMARY KEY,
            product_id VARCHAR(20) NOT NULL,
            price NUMERIC(20, 8) NOT NULL,
            volume_24h NUMERIC(30, 8),
            event_time TIMESTAMPTZ,
            received_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
        );
        """

        cursor.execute(create_table_query)

        connection.commit()

        print("Successfully connected to PostgreSQL!")
        print("Table 'market_data' created successfully!")

        cursor.close()
        connection.close()

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    create_table()