
import logging

from src.extract import extract_all
from src.transform import transform_all
from src.validation import validate_all
from src.load import create_db_engine, load_all_data, verify_loaded_data


# Configure pipeline logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/pipeline.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def run_pipeline():

    engine = None

    try:
        logger.info("====================================")
        logger.info("E-COMMERCE ETL PIPELINE STARTED")
        logger.info("====================================")

        # STEP 1: EXTRACT
        logger.info("STEP 1: Starting data extraction")

        extracted_data = extract_all()

        logger.info("Data extraction completed")

        # STEP 2: TRANSFORM
        logger.info("STEP 2: Starting data transformation")

        transformed_data = transform_all(extracted_data)

        logger.info("Data transformation completed")

        # STEP 3: VALIDATE
        logger.info("STEP 3: Starting data validation")

        validate_all(transformed_data)

        logger.info("Data validation completed")

        # STEP 4: LOAD
        logger.info("STEP 4: Starting PostgreSQL loading")

        engine = create_db_engine()

        load_all_data(engine, transformed_data)

        logger.info("Data loading completed")

        # STEP 5: VERIFY
        logger.info("STEP 5: Verifying database records")

        verify_loaded_data(engine)

        logger.info("====================================")
        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("====================================")

    except Exception:
        logger.exception("ETL PIPELINE FAILED")
        raise

    finally:
        if engine is not None:
            engine.dispose()
            logger.info("Database connection closed")


if __name__ == "__main__":
    run_pipeline()
