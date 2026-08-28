import logging
import time
from typing import Any, Dict, List, Optional
import requests

# Set up logging for tracking execution flow
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()],
)
logger = logging.getLogger(__name__)

# Free CoinGecko Endpoint for market data
COINGECKO_MARKETS_URL = "https://api.coingecko.com/api/v3/coins/markets"


def fetch_crypto_market_data(
    vs_currency: str = "usd",
    per_page: int = 25,
    max_retries: int = 3,
    backoff_factor: int = 2,
) -> List[Dict[str, Any]]:
    """Extracts top market capitalization cryptocurrency data from CoinGecko API.

    Features exponential backoff retry logic to handle rate limits gracefully.
    """
    params = {
        "vs_currency": vs_currency,
        "order": "market_cap_desc",
        "per_page": per_page,
        "page": 1,
        "sparkline": "false",
    }

    headers = {"Accept": "application/json"}

    for attempt in range(1, max_retries + 1):
        try:
            logger.info(
                f"Fetching data from CoinGecko API (Attempt {attempt}/{max_retries})..."
            )
            response = requests.get(
                COINGECKO_MARKETS_URL,
                params=params,
                headers=headers,
                timeout=10,
            )

            # Raise error for non-200 status codes
            response.raise_for_status()

            data = response.json()
            logger.info(f"Successfully extracted {len(data)} market records.")
            return data

        except requests.exceptions.HTTPError as http_err:
            status_code = (
                response.status_code if "response" in locals() else None
            )
            logger.warning(
                f"HTTP error occurred: {http_err} (Status Code: {status_code})"
            )

            # If hit by Rate Limit (HTTP 429), wait before retrying
            if status_code == 429:
                sleep_time = backoff_factor**attempt
                logger.warning(
                    f"Rate limit reached. Retrying in {sleep_time} seconds..."
                )
                time.sleep(sleep_time)
            else:
                if attempt == max_retries:
                    raise http_err

        except requests.exceptions.RequestException as req_err:
            logger.error(f"Network error during extraction: {req_err}")
            if attempt == max_retries:
                raise req_err
            time.sleep(backoff_factor**attempt)

    return []


if __name__ == "__main__":
    # Test extraction module independently
    data = fetch_crypto_market_data(per_page=5)
    if data:
        print("\n--- Extraction Sample Output ---")
        print(f"Coin: {data[0]['name']} ({data[0]['symbol'].upper()})")
        print(f"Price: ${data[0]['current_price']}")
        print(f"Market Cap: ${data[0]['market_cap']:,}")