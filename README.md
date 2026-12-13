# 🚀 Automated API ETL Pipeline with PostgreSQL | Python Data Engineering Project

[![CI](https://github.com/sohamdeokar101-coder/automated-api-etl-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/sohamdeokar101-coder/automated-api-etl-pipeline/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)


<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"/>
</p>

A **production-style Python ETL (Extract → Transform → Load) pipeline** that fetches live cryptocurrency market data from the **CoinGecko API**, validates and transforms it using **Pydantic** and **Pandas**, and loads the cleaned dataset into **PostgreSQL** using **SQLAlchemy**.

This project demonstrates real-world **Data Engineering fundamentals** including API ingestion, schema validation, retry mechanisms, logging, database loading, environment configuration, and automated pipeline orchestration.

---

## 📌 Project Overview

The pipeline performs the complete ETL lifecycle:

* Extracts live cryptocurrency market data from the CoinGecko REST API.
* Cleans and validates every record with a strict Pydantic schema.
* Converts raw JSON into an analytics-ready Pandas DataFrame.
* Loads transformed data into PostgreSQL.
* Stores execution logs for monitoring and debugging.
* Includes automated unit tests using Pytest.

The pipeline is modular, reusable, and designed following common Data Engineering project architecture.

---

# 🏗️ ETL Pipeline Architecture

```text
                   CoinGecko REST API
                           │
                           ▼
                ┌─────────────────────┐
                │   Extract Layer      │
                │ requests + Retry API │
                └─────────┬───────────┘
                          │ Raw JSON
                          ▼
                ┌─────────────────────┐
                │ Transform Layer      │
                │ Pandas + Pydantic    │
                │ Cleaning Validation  │
                └─────────┬───────────┘
                          │ DataFrame
                          ▼
                ┌─────────────────────┐
                │   Load Layer         │
                │ SQLAlchemy           │
                │ PostgreSQL           │
                └─────────┬───────────┘
                          │
                          ▼
                PostgreSQL Database
                crypto_market_data
                          │
                          ▼
                 Analytics / BI Ready
```

---

# ⚙️ Technology Stack

| Category              | Technologies          |
| --------------------- | --------------------- |
| Language              | Python 3.11+          |
| API Extraction        | Requests              |
| Data Transformation   | Pandas                |
| Data Validation       | Pydantic              |
| Database              | PostgreSQL            |
| ORM / Connector       | SQLAlchemy            |
| Environment Variables | python-dotenv         |
| Testing               | Pytest                |
| Logging               | Python Logging Module |

---

# 📂 Project Structure

```text
automated-api-etl-pipeline/
│
├── main.py                     # ETL pipeline orchestrator
│
├── src/
│   ├── extract.py              # CoinGecko API extraction
│   ├── transform.py            # Validation & transformation
│   ├── load.py                 # PostgreSQL loading
│   └── __init__.py
│
├── tests/
│   └── test_pipeline.py        # Unit tests
│
├── logs/
│   └── pipeline.log            # Pipeline execution logs
│
├── .env                        # Database credentials
├── requirements.txt            # Python dependencies
└── README.md
```

---

# 🔄 ETL Workflow

## Step 1 — Extract

The pipeline calls the CoinGecko Markets endpoint.

### API Endpoint

```http
GET /api/v3/coins/markets
```

### Features

* Fetches top cryptocurrencies by market capitalization.
* Configurable number of records.
* Exponential retry mechanism.
* Graceful handling of API failures.

### Parameters Used

| Parameter | Value                 |
| --------- | --------------------- |
| Currency  | USD                   |
| Order     | Market Cap Descending |
| Sparkline | False                 |
| Page      | 1                     |
| Records   | Configurable          |

Example output fields include:

* id
* symbol
* name
* current_price
* market_cap
* total_volume
* high_24h
* low_24h
* price_change_percentage_24h

---

## Step 2 — Transform

The raw API response is transformed into a clean DataFrame.

### Transformation Tasks

* Remove unnecessary nested fields.
* Standardize column names.
* Convert JSON into tabular format.
* Handle missing values.
* Add ingestion timestamp.
* Validate schema.

### Pydantic Validation

Each row is validated using a strict schema.

Validation includes:

* Non-negative price.
* Non-negative market capitalization.
* Numeric volume fields.
* Optional handling of missing high/low prices.

Invalid records are skipped without crashing the pipeline.

---

## Step 3 — Load

Validated records are inserted into PostgreSQL.

### Loading Features

* SQLAlchemy database engine.
* Environment-driven configuration.
* Automatic table creation.
* Append mode for historical storage.
* Error handling during insertion.

Target table:

```sql
crypto_market_data
```

---

# 🗃️ PostgreSQL Database Schema

| Column                      | Data Type |
| --------------------------- | --------- |
| id                          | VARCHAR   |
| symbol                      | VARCHAR   |
| name                        | VARCHAR   |
| current_price               | FLOAT     |
| market_cap                  | FLOAT     |
| total_volume                | FLOAT     |
| high_24h                    | FLOAT     |
| low_24h                     | FLOAT     |
| price_change_percentage_24h | FLOAT     |
| ingestion_timestamp         | TIMESTAMP |

This schema stores historical snapshots every pipeline execution.

---

# 📥 Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/automated-api-etl-pipeline.git

cd automated-api-etl-pipeline
```

## 2. Create Virtual Environment

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🐘 PostgreSQL Setup

Create a PostgreSQL database.

```sql
CREATE DATABASE crypto_analytics;
```

Create a `.env` file.

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=crypto_analytics
```

The pipeline automatically reads these credentials using **python-dotenv**.

---

# ▶️ Run the Pipeline

Execute:

```bash
python main.py
```

---

# ✅ Sample Pipeline Execution

```text
==========================================
🚀 Starting Automated API ETL Pipeline Execution
==========================================

Step 1/3: Extracting top 25 crypto market records...

Fetching data from CoinGecko API (Attempt 1/3)...

Successfully extracted 25 market records.

Step 2/3: Transforming raw payload and validating schema...

Successfully transformed 25 records into clean DataFrame.

Step 3/3: Loading transformed records into PostgreSQL...

Successfully inserted 25 rows into PostgreSQL table 'crypto_market_data'.

==========================================
✅ Pipeline completed successfully in 0.67s!
==========================================
```

The pipeline writes logs both to the console and to:

```text
logs/pipeline.log
```

---

# 📊 Verify Data in PostgreSQL

Connect to PostgreSQL.

```bash
psql -U postgres -d crypto_analytics
```

Run:

```sql
SELECT *
FROM crypto_market_data
LIMIT 10;
```

Example:

| symbol | current_price | market_cap |
| ------ | ------------- | ---------- |
| BTC    | 114000        | 2.28T      |
| ETH    | 4300          | 518B       |
| BNB    | 890           | 123B       |

---

# 📝 Logging

The project includes centralized logging.

### Logged Information

* Pipeline start/end time.
* API extraction status.
* Retry attempts.
* Validation progress.
* Database insertion status.
* Error messages.

Example:

```text
2026-08-28 17:26:27 INFO Starting Automated API ETL Pipeline Execution

2026-08-28 17:26:28 INFO Successfully extracted 25 market records.

2026-08-28 17:26:28 INFO Successfully inserted 25 rows into PostgreSQL.
```

---

# 🧪 Unit Testing

Run tests using Pytest.

```bash
pytest
```

Run with verbose output.

```bash
pytest -v
```

The tests validate:

* Extraction response.
* Transformation schema.
* Empty input handling.
* Data loading behavior.

---

# 🔐 Error Handling

The pipeline is designed with production-style resilience.

### API Layer

* Retry mechanism.
* Timeout handling.
* Connection exception handling.

### Transformation Layer

* Row-level validation.
* Skip invalid records.
* Type safety.

### Load Layer

* Database connection handling.
* Empty DataFrame checks.
* SQL insertion exceptions.

---

# 📈 Features Implemented

* REST API Extraction
* Exponential Retry Logic
* JSON Parsing
* Pandas Transformation
* Pydantic Schema Validation
* PostgreSQL Loading
* SQLAlchemy Integration
* Environment Variable Configuration
* Logging System
* Modular ETL Architecture
* Automated Unit Tests

---

# 📸 Project Screenshots (Add Here)

You can add screenshots after uploading them to GitHub.

### Pipeline Execution

```text
assets/pipeline_execution.png
```

### PostgreSQL Table

```text
assets/postgresql_table.png
```

### pgAdmin Verification

```text
assets/pgadmin_result.png
```

---

# 🚀 Future Improvements

Planned enhancements include:

* Apache Airflow DAG orchestration.
* Docker containerization.
* Incremental historical loading.
* Data quality reports.
* Kafka streaming ingestion.
* AWS S3 backup storage.
* Grafana monitoring dashboard.
* CI/CD with GitHub Actions.

---

# 💡 Data Engineering Concepts Demonstrated

| Concept                   | Implemented |
| ------------------------- | ----------- |
| ETL Architecture          | ✅           |
| REST API Integration      | ✅           |
| Retry Strategy            | ✅           |
| Schema Validation         | ✅           |
| Environment Configuration | ✅           |
| Logging                   | ✅           |
| PostgreSQL Integration    | ✅           |
| SQLAlchemy                | ✅           |
| Unit Testing              | ✅           |
| Modular Project Design    | ✅           |

---

# 🎯 Learning Outcomes

This project demonstrates practical experience with:

* Building production-style ETL pipelines in Python.
* Extracting live data from public APIs.
* Designing validation-first transformation pipelines.
* Loading structured datasets into relational databases.
* Writing maintainable modular Data Engineering code.
* Implementing logging, configuration management, and testing.

---

# 👨‍💻 Author

**Soham Deokar**

Master's Student — Web & Data Science, Germany

Interested in **Data Engineering • Data Analytics • Machine Learning • AI Systems**

If you found this project useful, consider giving it a ⭐ on GitHub.

---

## 🧪 Development

```bash
cp .env.example .env   # then fill in your local settings (never commit .env)
pip install ruff pytest
ruff check .      # lint
ruff format .     # auto-format
pytest            # run the test suite
```

Every push and pull request runs the same checks in GitHub Actions (`.github/workflows/ci.yml`).

## 📄 License

Released under the [MIT License](LICENSE).
