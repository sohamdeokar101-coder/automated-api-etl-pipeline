import logging
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Load database credentials from .env file
load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()],
)
logger = logging.getLogger(__name__)


def get_db_engine():
    """Creates an SQLAlchemy database engine using credentials from environment variables."""
    db_user = os.getenv("DB_USER", "postgres")
    db_password = os.getenv("DB_PASSWORD", "postgres")
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = os.getenv("DB_PORT", "5432")
    db_name = os.getenv("DB_NAME", "crypto_analytics")

    # URL.create escapes special characters in the password (unlike an f-string).
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=db_user,
        password=db_password,
        host=db_host,
        port=int(db_port),
        database=db_name,
    )
    return create_engine(database_url, pool_pre_ping=True)


def load_data_to_postgres(df: pd.DataFrame, table_name: str = "crypto_market_data") -> bool:
    """Loads a Pandas DataFrame into a PostgreSQL table.

    Appends new historical records to preserve time-series data.
    """
    if df.empty:
        logger.warning("DataFrame is empty. Skipping database load.")
        return False

    try:
        engine = get_db_engine()
        logger.info(f"Connecting to PostgreSQL database to load {len(df)} records...")

        # Write records into PostgreSQL table (appends rows for time-series monitoring)
        df.to_sql(name=table_name, con=engine, if_exists="append", index=False)

        logger.info(f"Successfully inserted {len(df)} rows into PostgreSQL table '{table_name}'.")
        return True

    except Exception as err:
        logger.error(f"Failed to load data into PostgreSQL: {err}")
        raise err


if __name__ == "__main__":
    # Test database connection and loading independently
    from extract import fetch_crypto_market_data
    from transform import transform_market_data

    raw_data = fetch_crypto_market_data(per_page=3)
    df_clean = transform_market_data(raw_data)
    load_data_to_postgres(df_clean)
