
from pathlib import Path
import logging
import pandas as pd


# --------------------------------------------------
# 1. Project configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

DATASET_FILES = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
}


# --------------------------------------------------
# 2. Logging configuration
# --------------------------------------------------

logger = logging.getLogger(__name__)


# --------------------------------------------------
# 3. Extract one CSV file
# --------------------------------------------------

def extract_csv(dataset_name: str, filename: str) -> pd.DataFrame:
    """
    Read one CSV file and return its contents
    as a Pandas DataFrame.
    """

    file_path = RAW_DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    logger.info("Extracting dataset: %s", dataset_name)

    df = pd.read_csv(file_path)

    logger.info(
        "Extracted %s: %s rows and %s columns",
        dataset_name,
        len(df),
        len(df.columns)
    )

    return df


# --------------------------------------------------
# 4. Extract all datasets
# --------------------------------------------------

def extract_all() -> dict[str, pd.DataFrame]:
    """
    Extract all configured CSV datasets.

    Returns:
        Dictionary containing dataset names
        and their corresponding DataFrames.
    """

    extracted_data = {}

    logger.info("Starting data extraction...")

    for dataset_name, filename in DATASET_FILES.items():

        df = extract_csv(dataset_name, filename)

        extracted_data[dataset_name] = df

    logger.info("All datasets extracted successfully.")

    return extracted_data


# --------------------------------------------------
# 5. Print extraction summary
# --------------------------------------------------

def print_extraction_summary(
    extracted_data: dict[str, pd.DataFrame]
) -> None:

    print("\n" + "=" * 60)
    print("DATA EXTRACTION SUMMARY")
    print("=" * 60)

    total_rows = 0

    for name, df in extracted_data.items():

        print(f"\nDataset: {name}")
        print(f"Rows: {len(df):,}")
        print(f"Columns: {len(df.columns)}")

        total_rows += len(df)

    print("\n" + "-" * 60)
    print(f"Total extracted rows: {total_rows:,}")
    print(f"Total datasets: {len(extracted_data)}")
    print("=" * 60)


# --------------------------------------------------
# 6. Run independently for testing
# --------------------------------------------------

if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    datasets = extract_all()

    print_extraction_summary(datasets)
