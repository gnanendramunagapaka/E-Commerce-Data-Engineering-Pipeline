
import pandas as pd


def validate_missing_values(data):
    """Report missing values in every dataset."""

    print("\n1. MISSING VALUE CHECK")
    print("-" * 50)

    for name, df in data.items():
        missing = df.isnull().sum()
        missing = missing[missing > 0]

        print(f"\nDataset: {name}")

        if missing.empty:
            print("No missing values found.")
        else:
            for column, count in missing.items():
                percentage = (count / len(df)) * 100
                print(
                    f"{column}: {count} missing "
                    f"({percentage:.2f}%)"
                )


def validate_duplicates(data):
    """Check duplicate rows and primary keys."""

    print("\n2. DUPLICATE CHECK")
    print("-" * 50)

    primary_keys = {
        "orders": ["order_id"],
        "customers": ["customer_id"],
        "products": ["product_id"],
        "sellers": ["seller_id"],
        "payments": ["order_id", "payment_sequential"],
        "order_items": ["order_id", "order_item_id"],
    }

    for name, df in data.items():
        duplicate_rows = df.duplicated().sum()

        print(f"\nDataset: {name}")
        print(f"Duplicate rows: {duplicate_rows}")

        keys = primary_keys.get(name)

        if keys:
            duplicate_keys = df.duplicated(
                subset=keys
            ).sum()

            print(f"Duplicate key combinations: {duplicate_keys}")


def validate_numeric_values(data):
    """Check invalid numeric business values."""

    print("\n3. NUMERIC VALUE CHECK")
    print("-" * 50)

    checks = {
        "order_items": {
            "price": lambda s: s < 0,
            "freight_value": lambda s: s < 0,
            "order_item_id": lambda s: s <= 0,
        },
        "payments": {
            "payment_value": lambda s: s < 0,
            "payment_installments": lambda s: s <= 0,
        },
        "products": {
            "product_weight_g": lambda s: s < 0,
            "product_length_cm": lambda s: s < 0,
            "product_height_cm": lambda s: s < 0,
            "product_width_cm": lambda s: s < 0,
        },
    }

    for dataset_name, columns in checks.items():
        df = data[dataset_name]

        print(f"\nDataset: {dataset_name}")

        for column, condition in columns.items():
            if column in df.columns:
                invalid_count = condition(df[column]).sum()

                print(
                    f"{column}: {invalid_count} invalid values"
                )
    print("\nPayment records with zero or negative installments:")

    invalid_payments = data["payments"][
        data["payments"]["payment_installments"] <= 0
    ]

    print(invalid_payments.to_string(index=False))


def validate_relationships(data):
    """Check foreign key relationships between datasets."""

    print("\n4. RELATIONSHIP CHECK")
    print("-" * 50)

    relationships = [
        ("orders", "customer_id", "customers", "customer_id"),
        ("order_items", "order_id", "orders", "order_id"),
        ("order_items", "product_id", "products", "product_id"),
        ("order_items", "seller_id", "sellers", "seller_id"),
        ("payments", "order_id", "orders", "order_id"),
    ]

    for child_name, child_column, parent_name, parent_column in relationships:

        child_df = data[child_name]
        parent_df = data[parent_name]

        parent_keys = set(
            parent_df[parent_column].dropna()
        )

        child_keys = child_df[child_column]

        unmatched = (
            child_keys.notna()
            & ~child_keys.isin(parent_keys)
        ).sum()

        print(
            f"{child_name}.{child_column} -> "
            f"{parent_name}.{parent_column}: "
            f"{unmatched} unmatched records"
        )


def validate_all(data):
    """Run all data quality checks."""

    print("\n======================================")
    print("       DATA QUALITY VALIDATION")
    print("======================================")

    validate_missing_values(data)
    validate_duplicates(data)
    validate_numeric_values(data)
    validate_relationships(data)

    print("\n======================================")
    print("     VALIDATION COMPLETED")
    print("======================================")


if __name__ == "__main__":

    from src.extract import extract_all
    from src.transform import transform_all

    extracted_data = extract_all()
    transformed_data = transform_all(extracted_data)

    validate_all(transformed_data)
