
import getpass

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from src.extract import extract_all
from src.transform import transform_all


# PostgreSQL connection settings
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "ecommerce_db"
DB_USER = "postgres"


# Parent tables must be loaded before dependent tables.
LOAD_ORDER = [
    "customers",
    "sellers",
    "products",
    "orders",
    "order_items",
    "payments",
]


def create_db_engine():
    """Create a secure PostgreSQL connection."""

    password = getpass.getpass(
        "Enter your PostgreSQL password: "
    )

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=DB_USER,
        password=password,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
    )

    engine = create_engine(
        connection_url,
        pool_pre_ping=True
    )

    return engine



def load_all_data(engine, data):
    """Load data safely and avoid duplicate inserts."""

    print("\nStarting PostgreSQL data loading...")

    # Check existing records in all six tables
    existing_counts = {}

    with engine.connect() as connection:
        for table_name in LOAD_ORDER:
            count = connection.execute(
                text(f'SELECT COUNT(*) FROM public."{table_name}"')
            ).scalar_one()

            existing_counts[table_name] = count

    # Expected record counts from transformed datasets
    expected_counts = {
        table_name: len(data[table_name])
        for table_name in LOAD_ORDER
    }

    # Case 1: All tables already contain expected records
    if existing_counts == expected_counts:
        print("\nAll datasets are already loaded.")
        print("Existing record counts match the source datasets.")
        print("Skipping data insertion to prevent duplicates.")
        return

    # Case 2: All tables are empty - perform initial load
    if all(count == 0 for count in existing_counts.values()):

        print("\nDatabase tables are empty.")
        print("Starting initial data load...")

        with engine.begin() as connection:

            for table_name in LOAD_ORDER:

                dataframe = data[table_name]

                print(f"\nLoading table: {table_name}")
                print(f"Records to load: {len(dataframe)}")

                dataframe.to_sql(
                    name=table_name,
                    con=connection,
                    schema="public",
                    if_exists="append",
                    index=False,
                    chunksize=1000,
                    method="multi",
                )

                print(f"Successfully loaded: {table_name}")

        print("\nAll datasets loaded successfully!")
        return

    # Case 3: Partial or mismatched data - stop safely
    print("\nDatabase contains partial or mismatched data.")

    for table_name in LOAD_ORDER:
        print(
            f"{table_name}: "
            f"Existing={existing_counts[table_name]}, "
            f"Expected={expected_counts[table_name]}"
        )

    raise RuntimeError(
        "Database state does not match the source datasets. "
        "Loading stopped to prevent inconsistent data."
    )



def verify_loaded_data(engine):
    """Verify record counts in PostgreSQL."""

    print("\nPOSTGRESQL DATA VERIFICATION")
    print("-" * 45)

    total_records = 0

    with engine.connect() as connection:

        for table_name in LOAD_ORDER:

            count = connection.execute(
                text(f'SELECT COUNT(*) FROM public."{table_name}"')
            ).scalar_one()

            print(f"{table_name}: {count:,} records")
            total_records += count

    print("-" * 45)
    print(f"Total records loaded: {total_records:,}")


if __name__ == "__main__":

    # Extract original CSV datasets
    extracted_data = extract_all()

    # Transform datasets before loading
    transformed_data = transform_all(extracted_data)

    # Create PostgreSQL connection
    engine = create_db_engine()

    try:
        # Load transformed datasets
        load_all_data(engine, transformed_data)

        # Verify database record counts
        verify_loaded_data(engine)

    except Exception as error:
        print("\nDATA LOADING FAILED")
        print(f"Error: {error}")
        raise

    finally:
        engine.dispose()
