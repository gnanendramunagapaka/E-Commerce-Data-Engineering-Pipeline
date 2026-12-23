
import pandas as pd

from src.validation import (
    validate_missing_values,
    validate_duplicates,
    validate_numeric_values,
    validate_relationships,
)


def test_missing_values_are_detected(capsys):
    data = {
        "orders": pd.DataFrame({
            "order_id": ["O1", "O2"],
            "order_status": ["delivered", None],
        })
    }

    validate_missing_values(data)

    output = capsys.readouterr().out
    assert "order_status" in output


def test_duplicate_primary_keys_are_detected(capsys):
    data = {
        "orders": pd.DataFrame({
            "order_id": ["O1", "O1"],
        })
    }

    validate_duplicates(data)

    output = capsys.readouterr().out
    assert "orders" in output
    assert "1" in output


def test_negative_order_item_price_is_detected(capsys):
    data = {
        "order_items": pd.DataFrame({
            "price": [-10.0, 100.0],
            "freight_value": [5.0, 10.0],
            "order_item_id": [1, 2],
        }),
        "payments": pd.DataFrame({
            "payment_value": [50.0],
            "payment_installments": [1],
        }),
        "products": pd.DataFrame({
            "product_weight_g": [100],
            "product_length_cm": [10],
            "product_height_cm": [5],
            "product_width_cm": [8],
        }),
    }

    validate_numeric_values(data)

    output = capsys.readouterr().out
    assert "price: 1 invalid values" in output


def test_unmatched_relationship_is_detected(capsys):
    data = {
        "customers": pd.DataFrame({
            "customer_id": ["C1"],
        }),
        "orders": pd.DataFrame({
            "order_id": ["O1", "O2"],
            "customer_id": ["C1", "C2"],
        }),
        "order_items": pd.DataFrame({
            "order_id": ["O1"],
            "product_id": ["P1"],
            "seller_id": ["S1"],
        }),
        "products": pd.DataFrame({
            "product_id": ["P1"],
        }),
        "sellers": pd.DataFrame({
            "seller_id": ["S1"],
        }),
        "payments": pd.DataFrame({
            "order_id": ["O1"],
        }),
    }

    validate_relationships(data)

    output = capsys.readouterr().out
    assert "orders.customer_id" in output
    assert "1 unmatched records" in output
