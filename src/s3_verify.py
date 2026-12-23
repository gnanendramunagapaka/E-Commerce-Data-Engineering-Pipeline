
from src.s3_client import create_s3_client, S3_BUCKET_NAME

EXPECTED_FILES = [
    "olist_orders_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_products_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_sellers_dataset.csv",
]


def verify_s3_files():
    s3_client = create_s3_client()

    response = s3_client.list_objects_v2(
        Bucket=S3_BUCKET_NAME,
        Prefix="raw/"
    )

    uploaded_files = {
        obj["Key"].removeprefix("raw/")
        for obj in response.get("Contents", [])
        if obj["Key"].startswith("raw/")
        and obj["Key"] != "raw/"
    }

    print("\nS3 DATA VERIFICATION")
    print("-" * 45)

    for filename in EXPECTED_FILES:
        if filename in uploaded_files:
            print(f"FOUND: {filename}")
        else:
            print(f"MISSING: {filename}")

    missing_files = set(EXPECTED_FILES) - uploaded_files

    print("-" * 45)
    print(f"Expected files: {len(EXPECTED_FILES)}")
    print(f"Found files: {len(EXPECTED_FILES) - len(missing_files)}")

    if missing_files:
        raise RuntimeError("Some expected S3 files are missing.")

    print("All six S3 files verified successfully!")


if __name__ == "__main__":
    verify_s3_files()
