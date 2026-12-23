
from pathlib import Path

from src.s3_client import create_s3_client, S3_BUCKET_NAME

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

DATASET_FILES = [
    "olist_orders_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_products_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_sellers_dataset.csv",
]


def upload_raw_files():
    """Upload all raw Olist CSV files to the S3 raw folder."""

    s3_client = create_s3_client()

    print("\nStarting S3 upload...\n")

    for filename in DATASET_FILES:
        local_file = RAW_DATA_DIR / filename

        if not local_file.exists():
            raise FileNotFoundError(
                f"Dataset not found: {local_file}"
            )

        s3_key = f"raw/{filename}"

        s3_client.upload_file(
            str(local_file),
            S3_BUCKET_NAME,
            s3_key
        )

        print(f"Uploaded successfully: {filename}")

    print("\nAll six raw datasets uploaded successfully!")


if __name__ == "__main__":
    upload_raw_files()
