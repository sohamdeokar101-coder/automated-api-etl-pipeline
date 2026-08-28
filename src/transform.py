from datetime import datetime, timezone
import logging
from typing import Any, Dict, List, Optional
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()],
)
logger = logging.getLogger(__name__)


# 1. Pydantic Schema for strict row-level data validation
class CryptoMarketRecord(BaseModel):
    id: str
    symbol: str
    name: str
    current_price: float = Field(
        ..., ge=0, description="Current price must be non-negative"
    )
    market_cap: float = Field(
        ..., ge=0, description="Market cap must be non-negative"
    )
    total_volume: float = Field(default=0.0)
    high_24h: Optional[float] = None
    low_24h: Optional[float] = None
    price_change_percentage_24h: Optional[float] = None


def validate_and_clean_record(record: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Validates an individual record against the Pydantic schema."""
    try:
        validated_record = CryptoMarketRecord(**record)
        return validated_record.model_dump()
    except ValidationError as err:
        logger.warning(
            f"Record validation failed for coin '{record.get('id')}': {err}"
        )
        return None


def transform_market_data(raw_data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Transforms raw API JSON into a clean, schema-validated Pandas DataFrame."""
    if not raw_data:
        logger.warning("No data received for transformation.")
        return pd.DataFrame()

    logger.info(
        f"Starting data transformation for {len(raw_data)} raw records..."
    )

    # Validate each row against Pydantic schema
    cleaned_records = []
    for record in raw_data:
        validated = validate_and_clean_record(record)
        if validated:
            cleaned_records.append(validated)

    if not cleaned_records:
        logger.error("All records failed schema validation.")
        return pd.DataFrame()

    # Convert validated records into Pandas DataFrame
    df = pd.DataFrame(cleaned_records)

    # Standardize String Fields
    df["symbol"] = df["symbol"].str.upper().str.strip()
    df["name"] = df["name"].str.strip()

    # Handle Missing Values
    df["high_24h"] = df["high_24h"].fillna(df["current_price"])
    df["low_24h"] = df["low_24h"].fillna(df["current_price"])
    df["price_change_percentage_24h"] = df[
        "price_change_percentage_24h"
    ].fillna(0.0)

    # Data Type Enforcement
    df["current_price"] = df["current_price"].astype(float)
    df["market_cap"] = df["market_cap"].astype(float)
    df["total_volume"] = df["total_volume"].astype(float)

    # Add Pipeline Metadata (Auditability)
    df["extracted_at"] = datetime.now(timezone.utc)

    logger.info(
        f"Successfully transformed {len(df)} records into clean DataFrame."
    )
    return df


if __name__ == "__main__":
    # Test transformation independently with dummy extraction
    from extract import fetch_crypto_market_data

    raw_data = fetch_crypto_market_data(per_page=3)
    df_transformed = transform_market_data(raw_data)

    print("\n--- Transformed DataFrame Schema & Preview ---")
    print(df_transformed.info())
    print("\n", df_transformed.head())