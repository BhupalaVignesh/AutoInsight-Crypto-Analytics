# AutoInsight – Real-Time Cryptocurrency Market Analytics Platform

## Overview
AutoInsight is a real-time cryptocurrency market analytics platform that collects, processes, stores, and analyzes live cryptocurrency market data. It tracks Bitcoin (BTC), Ethereum (ETH), and Solana (SOL) using the Coinbase WebSocket API and presents market insights through interactive Power BI dashboards.

## Technologies Used
- Python
- Coinbase WebSocket API
- PostgreSQL
- SQL
- Power BI
- DAX

## Key Features
- Live cryptocurrency data collection using Coinbase WebSocket.
- Automated data storage in PostgreSQL.
- Historical price analysis.
- Latest, average, minimum, and maximum price tracking.
- Price change and market trend analysis.
- Market volatility and standard deviation analysis.
- Trading volume analysis.
- Moving average calculations.
- Automated rule-based market insights.
- Interactive Power BI dashboards with INR-based KPIs.

## Cryptocurrencies Tracked
- Bitcoin (BTC-USD)
- Ethereum (ETH-USD)
- Solana (SOL-USD)

## Project Workflow
1. Collect live cryptocurrency data through the Coinbase WebSocket API.
2. Process and validate incoming data using Python.
3. Store market records in PostgreSQL.
4. Perform analytical calculations using Python and SQL.
5. Connect PostgreSQL to Power BI.
6. Visualize market trends and insights through interactive dashboards.

## Project Structure
- `main.py` – Main application entry point.
- `coinbase_stream.py` – Coinbase WebSocket integration.
- `stream_to_db.py` – Live data storage pipeline.
- `database.py` – PostgreSQL database connection.
- `analytics.py` – Cryptocurrency market analysis.
- `test_db.py` – Database connection testing.
- `test_validation.py` – Data validation testing.
- `start_autoinsight.bat` – Application startup script.

---

## Dashboard Preview

### Page 1 – Cryptocurrency Market Overview

![Dashboard Page 1](https://github.com/BhupalaVignesh/AutoInsight-Crypto-Analytics/blob/main/Screenshots%20of%20Dashboard/Page-1.png)

### Page 2 – Detailed Market Analytics

![Dashboard Page 2](https://github.com/BhupalaVignesh/AutoInsight-Crypto-Analytics/blob/main/Screenshots%20of%20Dashboard/Page-2.png)

## Power BI Dashboard

Download the interactive Power BI dashboard:

[AutoInsight Dashboard (.pbix)](https://github.com/BhupalaVignesh/AutoInsight-Crypto-Analytics/tree/main/Dashboard.pbix)

Note: Live updates require a running data collection pipeline and access to a configured PostgreSQL database. The dashboard does not automatically connect to the author's local database.

## Security
Database credentials are managed through environment variables. The `.env` file is excluded from version control using `.gitignore`.

## Author
**Lagisetty Bhupala Vignesh**

- GitHub: https://github.com/BhupalaVignesh
- LinkedIn: https://www.linkedin.com/in/lagisetty-bhupala-vignesh/
