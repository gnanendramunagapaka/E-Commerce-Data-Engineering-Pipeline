
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Project paths and dataset configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
REPORT_DIR = PROJECT_ROOT / "docs"

DATASETS = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
}


def main():
    print("=" * 65)
    print("E-COMMERCE DATASET EXPLORATION")
    print("=" * 65)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # --------------------------------------------------
    # 2. Check files and load datasets
    # --------------------------------------------------

    data = {}

    for name, filename in DATASETS.items():
        file_path = RAW_DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Missing dataset: {file_path}"
            )

        df = pd.read_csv(file_path)
        data[name] = df

        print(f"\nLoaded: {filename}")
        print(f"Rows: {df.shape[0]:,}")
        print(f"Columns: {df.shape[1]}")

    # --------------------------------------------------
    # 3. Dataset profile
    # --------------------------------------------------

    profile = []

    for name, df in data.items():
        profile.append({
            "dataset": name,
            "rows": len(df),
            "columns": len(df.columns),
            "duplicate_rows": int(df.duplicated().sum()),
            "memory_mb": round(
                df.memory_usage(deep=True).sum() / (1024 ** 2), 2
            )
        })

    profile_df = pd.DataFrame(profile)
    profile_df.to_csv(
        REPORT_DIR / "dataset_profile.csv", index=False
    )

    # --------------------------------------------------
    # 4. Column data dictionary
    # --------------------------------------------------

    dictionary = []

    for name, df in data.items():
        for column in df.columns:
            dictionary.append({
                "dataset": name,
                "column": column,
                "data_type": str(df[column].dtype),
                "non_null_count": int(df[column].notna().sum()),
                "null_count": int(df[column].isna().sum())
            })

    dictionary_df = pd.DataFrame(dictionary)
    dictionary_df.to_csv(
        REPORT_DIR / "data_dictionary.csv", index=False
    )

    # --------------------------------------------------
    # 5. Missing value analysis
    # --------------------------------------------------

    missing_report = []

    for name, df in data.items():
        for column in df.columns:
            missing_count = int(df[column].isna().sum())

            missing_report.append({
                "dataset": name,
                "column": column,
                "missing_count": missing_count,
                "missing_percentage": round(
                    missing_count / len(df) * 100, 2
                ) if len(df) else 0
            })

    missing_df = pd.DataFrame(missing_report)
    missing_df.to_csv(
        REPORT_DIR / "missing_values_report.csv", index=False
    )

    # --------------------------------------------------
    # 6. Relationship and key validation
    # --------------------------------------------------

    relationships = [
        ("orders", "customer_id", "customers", "customer_id"),
        ("orders", "order_id", "order_items", "order_id"),
        ("orders", "order_id", "payments", "order_id"),
        ("order_items", "product_id", "products", "product_id"),
        ("order_items", "seller_id", "sellers", "seller_id"),
    ]

    relationship_report = []

    for parent, parent_key, child, child_key in relationships:

        parent_df = data[parent]
        child_df = data[child]

        parent_values = set(
            parent_df[parent_key].dropna().unique()
        )
        child_values = set(
            child_df[child_key].dropna().unique()
        )

        unmatched = child_values - parent_values

        relationship_report.append({
            "parent_dataset": parent,
            "parent_key": parent_key,
            "child_dataset": child,
            "child_key": child_key,
            "parent_unique_keys": len(parent_values),
            "child_unique_keys": len(child_values),
            "unmatched_child_keys": len(unmatched)
        })

    relationship_df = pd.DataFrame(relationship_report)
    relationship_df.to_csv(
        REPORT_DIR / "relationship_analysis.csv", index=False
    )

    # --------------------------------------------------
    # 7. Generate Markdown summary
    # --------------------------------------------------

    summary_lines = [
        "# Olist Dataset Exploration Report",
        "",
        "## Dataset overview",
        "",
        profile_df.to_markdown(index=False),
        "",
        "## Missing values",
        "",
        "Only columns containing missing values are listed.",
        "",
        missing_df[missing_df["missing_count"] > 0]
        .to_markdown(index=False),
        "",
        "## Dataset relationships",
        "",
        relationship_df.to_markdown(index=False),
        "",
        "## Important note",
        "",
        "This report describes the original data. No raw CSV files "
        "were modified or cleaned."
    ]

    summary_path = REPORT_DIR / "dataset_exploration.md"
    summary_path.write_text(
        "\n".join(summary_lines), encoding="utf-8"
    )

    # --------------------------------------------------
    # 8. Print results
    # --------------------------------------------------

    print("\n" + "=" * 65)
    print("DATASET PROFILE")
    print("=" * 65)
    print(profile_df.to_string(index=False))

    print("\n" + "=" * 65)
    print("RELATIONSHIP ANALYSIS")
    print("=" * 65)
    print(relationship_df.to_string(index=False))

    print("\n" + "=" * 65)
    print("EXPLORATION COMPLETED")
    print("=" * 65)

    print(f"\nReports saved in: {REPORT_DIR}")


if __name__ == "__main__":
    main()
