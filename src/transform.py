
import pandas as pd


# Columns that should be converted to datetime
DATETIME_COLUMNS = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "order_items": [
        "shipping_limit_date",
    ],
}


# Columns that should be converted to numeric types
NUMERIC_COLUMNS = {
    "order_items": [
        "order_item_id",
        "price",
        "freight_value",
    ],
    "payments": [
        "payment_sequential",
        "payment_installments",
        "payment_value",
    ],
    "products": [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ],
}


def transform_dataset(dataset_name, dataframe):
    """
    Clean and transform one dataset.
    The original extracted DataFrame is not modified.
    """

    df = dataframe.copy()

    print(f"\nTransforming: {dataset_name}")

    # Step 1: Remove unnecessary whitespace from text columns
    for column in df.select_dtypes(include=["object","str"]).columns:
        df[column] = df[column].map(
            lambda value: value.strip()
            if isinstance(value, str)
            else value
        )

    # Step 2: Convert date columns
    for column in DATETIME_COLUMNS.get(dataset_name, []):
        if column in df.columns:
            original_non_null = df[column].notna().sum()

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

            invalid_values = original_non_null - df[column].notna().sum()

            if invalid_values > 0:
                print(
                    f"  {column}: {invalid_values} invalid date values"
                )

    # Step 3: Convert numeric columns
    for column in NUMERIC_COLUMNS.get(dataset_name, []):
        if column in df.columns:
            original_non_null = df[column].notna().sum()

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            invalid_values = original_non_null - df[column].notna().sum()

            if invalid_values > 0:
                print(
                    f"  {column}: {invalid_values} invalid numeric values"
                )

    print(f"  Rows: {len(df)}")
    print(f"  Columns: {len(df.columns)}")
    print("  Transformation completed.")

    return df


def transform_all(extracted_data):
    """
    Transform all extracted datasets.
    """

    transformed_data = {}

    for dataset_name, dataframe in extracted_data.items():
        transformed_data[dataset_name] = transform_dataset(
            dataset_name,
            dataframe
        )

    print("\nAll datasets transformed successfully.")

    return transformed_data


if __name__ == "__main__":
    from src.extract import extract_all

    extracted_data = extract_all()
    transformed_data = transform_all(extracted_data)

    print("\nTransformation Summary")
    print("----------------------")

    total_rows = 0

    for name, dataframe in transformed_data.items():
        print(f"{name}: {len(dataframe)} rows")
        total_rows += len(dataframe)

    print(f"\nTotal transformed rows: {total_rows}")
