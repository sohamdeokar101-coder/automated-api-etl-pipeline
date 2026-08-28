import logging
import sys
import time
from src.extract import fetch_crypto_market_data
from src.transform import transform_market_data
from src.load import load_data_to_postgres

# Configure logging format and log file output
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("logs/pipeline.log", mode="a"),
    ],
)
logger = logging.getLogger("ETL_Pipeline")


def run_pipeline(records_to_fetch: int = 50):
    """Orchestrates the full ETL Data Pipeline execution flow."""
    start_time = time.time()
    logger.info("==========================================")
    logger.info("🚀 Starting Automated API ETL Pipeline Execution")
    logger.info("==========================================")

    try:
        # Step 1: Extraction
        logger.info(
            f"Step 1/3: Extracting top {records_to_fetch} crypto market records..."
        )
        raw_data = fetch_crypto_market_data(per_page=records_to_fetch)
        if not raw_data:
            logger.error(
                "Extraction failed or returned empty payload. Aborting pipeline."
            )
            return

        # Step 2: Transformation
        logger.info("Step 2/3: Transforming raw payload and validating schema...")
        df_clean = transform_market_data(raw_data)
        if df_clean.empty:
            logger.error("Transformation produced empty DataFrame. Aborting pipeline.")
            return

        # Step 3: Loading
        logger.info("Step 3/3: Loading transformed records into PostgreSQL...")
        success = load_data_to_postgres(df_clean)

        elapsed_time = round(time.time() - start_time, 2)
        if success:
            logger.info("==========================================")
            logger.info(
                f"✅ Pipeline completed successfully in {elapsed_time}s!"
            )
            logger.info("==========================================")
        else:
            logger.warning("Pipeline finished with warnings.")

    except Exception as e:
        logger.critical(f"❌ Pipeline execution failed unexpectedly: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Execute full pipeline fetching top 25 market coins
    run_pipeline(records_to_fetch=25)