
import pandas as pd

from src.extract import extract_all
from src.transform import transform_all


def test_transform_all_returns_six_datasets():
    extracted_data = extract_all()

    transformed_data = transform_all(extracted_data)

    assert len(transformed_data) == 6


def test_transformation_preserves_row_counts():
    extracted_data = extract_all()

    transformed_data = transform_all(extracted_data)

    for dataset_name in extracted_data:
        assert len(transformed_data[dataset_name]) == len(
            extracted_data[dataset_name]
        )


def test_order_dates_are_datetime():
    extracted_data = extract_all()

    transformed_data = transform_all(extracted_data)

    assert pd.api.types.is_datetime64_any_dtype(
        transformed_data["orders"]["order_purchase_timestamp"]
    )


def test_payment_values_are_numeric():
    extracted_data = extract_all()

    transformed_data = transform_all(extracted_data)

    assert pd.api.types.is_numeric_dtype(
        transformed_data["payments"]["payment_value"]
    )


def test_original_data_is_not_modified():
    extracted_data = extract_all()

    original_orders = extracted_data["orders"].copy()

    transform_all(extracted_data)

    pd.testing.assert_frame_equal(
        extracted_data["orders"],
        original_orders
    )
