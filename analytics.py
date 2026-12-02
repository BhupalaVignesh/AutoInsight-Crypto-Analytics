import psycopg2
import os
from dotenv import load_dotenv

# Load database credentials
load_dotenv()


def get_connection():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection


def get_current_prices():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT DISTINCT ON (product_id)
        product_id,
        price,
        event_time
    FROM market_data
    ORDER BY product_id, event_time DESC;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== CURRENT CRYPTO PRICES ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Price:", row[1])
        print("Last Updated:", row[2])
        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_price_statistics():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,
        MAX(price) AS highest_price,
        MIN(price) AS lowest_price,
        AVG(price) AS average_price
    FROM market_data
    GROUP BY product_id
    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== HISTORICAL PRICE ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Highest Price:", row[1])
        print("Lowest Price:", row[2])
        print("Average Price:", round(row[3], 2))
        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_price_changes():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    WITH price_data AS (
        SELECT
            product_id,
            FIRST_VALUE(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time ASC
            ) AS first_price,
            FIRST_VALUE(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time DESC
            ) AS latest_price
        FROM market_data
    )

    SELECT DISTINCT
        product_id,
        first_price,
        latest_price,
        ROUND(
            ((latest_price - first_price) / NULLIF(first_price, 0)) * 100,
            2
        ) AS percentage_change
    FROM price_data
    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== PRICE CHANGE ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("First Price:", row[1])
        print("Latest Price:", row[2])
        print("Percentage Change:", row[3], "%")

        if row[3] > 0:
            print("Market Movement: UP 📈")

        elif row[3] < 0:
            print("Market Movement: DOWN 📉")

        else:
            print("Market Movement: NO CHANGE")

        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_market_volatility():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,
        ROUND(AVG(price), 2) AS average_price,
        ROUND(STDDEV(price), 2) AS price_volatility
    FROM market_data
    GROUP BY product_id
    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== MARKET VOLATILITY ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Average Price:", row[1])
        print("Standard Deviation:", row[2])

        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_price_extremes():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,

        MAX(price) AS highest_price,
        MIN(price) AS lowest_price,

        (
            SELECT event_time
            FROM market_data m2
            WHERE m2.product_id = m1.product_id
            ORDER BY price DESC, event_time ASC
            LIMIT 1
        ) AS highest_price_time,

        (
            SELECT event_time
            FROM market_data m2
            WHERE m2.product_id = m1.product_id
            ORDER BY price ASC, event_time ASC
            LIMIT 1
        ) AS lowest_price_time

    FROM market_data m1
    GROUP BY product_id
    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== HIGHEST AND LOWEST PRICE ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Highest Price:", row[1])
        print("Highest Price Time:", row[3])
        print("Lowest Price:", row[2])
        print("Lowest Price Time:", row[4])

        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_volume_analysis():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,
        ROUND(AVG(volume_24h), 2) AS average_volume,
        MAX(volume_24h) AS highest_volume
    FROM market_data
    GROUP BY product_id
    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== TRADING VOLUME ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Average 24H Volume:", row[1])
        print("Highest 24H Volume:", row[2])

        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_moving_average():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    WITH moving_averages AS (

        SELECT
            product_id,
            price,
            event_time,

            AVG(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time, id
                ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
            ) AS ma5,

            AVG(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time, id
                ROWS BETWEEN 9 PRECEDING AND CURRENT ROW
            ) AS ma10,

            ROW_NUMBER() OVER (
                PARTITION BY product_id
                ORDER BY event_time DESC, id DESC
            ) AS row_num

        FROM market_data
    )

    SELECT
        product_id,
        price,
        ROUND(ma5, 2),
        ROUND(ma10, 2)
    FROM moving_averages
    WHERE row_num = 1
    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== MOVING AVERAGE ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Latest Price:", row[1])
        print("5-Period Moving Average:", row[2])
        print("10-Period Moving Average:", row[3])

        # Identify market trend
        if row[2] > row[3]:

            print("Market Trend: UPWARD 📈")

        elif row[2] < row[3]:

            print("Market Trend: DOWNWARD 📉")

        else:

            print("Market Trend: NEUTRAL ➖")

        print("------------------------------------------")

    cursor.close()
    connection.close()

def get_percentage_volatility():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,
        ROUND(AVG(price), 2) AS average_price,
        ROUND(STDDEV(price), 4) AS price_stddev,
        ROUND(
            (STDDEV(price) / NULLIF(AVG(price), 0)) * 100,
            2
        ) AS volatility_percentage

    FROM market_data

    GROUP BY product_id

    ORDER BY product_id;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== PERCENTAGE-BASED VOLATILITY ANALYSIS ==========\n")

    for row in results:

        print("Cryptocurrency:", row[0])
        print("Average Price:", row[1])
        print("Price Standard Deviation:", row[2])
        print("Volatility:", row[3], "%")

        print("------------------------------------------")

    cursor.close()
    connection.close()

def generate_market_insights():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,
        ROUND(
            (STDDEV(price) / NULLIF(AVG(price), 0)) * 100,
            2
        ) AS volatility
    FROM market_data
    GROUP BY product_id
    ORDER BY volatility DESC;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== AUTOMATED MARKET INSIGHTS ==========\n")

    # Volatility insights
    if results:

        highest = results[0]
        lowest = results[-1]

        print("1. HIGHEST VOLATILITY")
        print(
            f"{highest[0]} has the highest price volatility "
            f"at {highest[1]}%."
        )

        print("\n2. LOWEST VOLATILITY")
        print(
            f"{lowest[0]} has the lowest price volatility "
            f"at {lowest[1]}%."
        )

    # Moving average trend insights
    trend_query = """
    WITH moving_averages AS (
        SELECT
            product_id,

            AVG(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time, id
                ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
            ) AS ma5,

            AVG(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time, id
                ROWS BETWEEN 9 PRECEDING AND CURRENT ROW
            ) AS ma10,

            ROW_NUMBER() OVER (
                PARTITION BY product_id
                ORDER BY event_time DESC, id DESC
            ) AS row_num

        FROM market_data
    )

    SELECT product_id, ma5, ma10
    FROM moving_averages
    WHERE row_num = 1;
    """

    cursor.execute(trend_query)

    trends = cursor.fetchall()

    print("\n3. MARKET TREND INSIGHTS")

    for row in trends:

        if row[1] > row[2]:
            print(f"{row[0]} is showing an upward trend.")

        elif row[1] < row[2]:
            print(f"{row[0]} is showing a downward trend.")

        else:
            print(f"{row[0]} is showing a neutral trend.")

    print("\n===============================================")

    cursor.close()
    connection.close()

def generate_market_insights():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        product_id,
        ROUND(
            (STDDEV(price) / NULLIF(AVG(price), 0)) * 100,
            2
        ) AS volatility
    FROM market_data
    GROUP BY product_id
    ORDER BY volatility DESC;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== AUTOMATED MARKET INSIGHTS ==========\n")

    # Volatility insights
    if results:

        highest = results[0]
        lowest = results[-1]

        print("1. HIGHEST VOLATILITY")
        print(
            f"{highest[0]} has the highest price volatility "
            f"at {highest[1]}%."
        )

        print("\n2. LOWEST VOLATILITY")
        print(
            f"{lowest[0]} has the lowest price volatility "
            f"at {lowest[1]}%."
        )

    # Moving average trend insights
    trend_query = """
    WITH moving_averages AS (
        SELECT
            product_id,

            AVG(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time, id
                ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
            ) AS ma5,

            AVG(price) OVER (
                PARTITION BY product_id
                ORDER BY event_time, id
                ROWS BETWEEN 9 PRECEDING AND CURRENT ROW
            ) AS ma10,

            ROW_NUMBER() OVER (
                PARTITION BY product_id
                ORDER BY event_time DESC, id DESC
            ) AS row_num

        FROM market_data
    )

    SELECT product_id, ma5, ma10
    FROM moving_averages
    WHERE row_num = 1;
    """

    cursor.execute(trend_query)

    trends = cursor.fetchall()

    print("\n3. MARKET TREND INSIGHTS")

    for row in trends:

        if row[1] > row[2]:
            print(f"{row[0]} is showing an upward trend.")

        elif row[1] < row[2]:
            print(f"{row[0]} is showing a downward trend.")

        else:
            print(f"{row[0]} is showing a neutral trend.")

    print("\n===============================================")

    cursor.close()
    connection.close()

if __name__ == "__main__":

    try:
        print("\n========== AUTOINSIGHT ANALYTICS REPORT ==========")

        get_current_prices()

        get_price_statistics()

        get_price_changes()

        get_market_volatility()

        get_price_extremes()

        get_volume_analysis()

        get_moving_average()

        get_percentage_volatility()

        generate_market_insights()

        print("\n========== ANALYTICS EXECUTION COMPLETED ==========")

    except Exception as error:
        print("Analytics error:", error)