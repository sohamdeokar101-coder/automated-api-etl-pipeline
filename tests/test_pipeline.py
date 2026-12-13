from src.transform import CryptoMarketRecord, transform_market_data


def test_pydantic_schema_valid_record():
    """Test that a valid dictionary parses correctly into the Pydantic schema."""
    sample_data = {
        "id": "bitcoin",
        "symbol": "btc",
        "name": "Bitcoin",
        "current_price": 50000.0,
        "market_cap": 1000000000.0,
        "total_volume": 5000000.0,
        "high_24h": 51000.0,
        "low_24h": 49000.0,
        "price_change_percentage_24h": 2.5,
    }
    record = CryptoMarketRecord(**sample_data)
    assert record.id == "bitcoin"
    assert record.symbol == "btc"
    assert record.current_price == 50000.0


def test_transform_market_data():
    """Test full raw data transformation into a clean DataFrame."""
    mock_raw_data = [
        {
            "id": "ethereum",
            "symbol": "eth",
            "name": "Ethereum ",
            "current_price": 3000.0,
            "market_cap": 350000000.0,
            "total_volume": 2000000.0,
            "high_24h": 3100.0,
            "low_24h": 2900.0,
            "price_change_percentage_24h": 1.2,
        }
    ]

    df = transform_market_data(mock_raw_data)

    assert not df.empty
    assert df["symbol"].iloc[0] == "ETH"  # Symbol converted to uppercase
    assert df["name"].iloc[0] == "Ethereum"  # Whitespace stripped
    assert "extracted_at" in df.columns  # Audit timestamp added
