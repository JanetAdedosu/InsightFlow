
import pandas as pd

from backend.services.analyzer import analyze_dataframe


def test_analyze_dataframe_counts_rows_and_columns():
    df = pd.DataFrame({
        "product": ["Phone", "Laptop"],
        "quantity": [2, 1],
        "price": [500, 1000]
    })

    result = analyze_dataframe(df)

    assert result["total_rows"] == 2
    assert result["total_columns"] == 3


def test_analyze_dataframe_calculates_revenue():
    df = pd.DataFrame({
        "product": ["Phone", "Laptop"],
        "quantity": [3, 1],
        "price": [500, 1000]
    })

    result = analyze_dataframe(df)

    assert result["total_revenue"] == 2500
    assert result["total_units_sold"] == 4
    assert result["best_selling_product"] == "Phone"


def test_analyze_dataframe_detects_missing_values():
    df = pd.DataFrame({
        "product": ["Phone", None],
        "quantity": [2, 1],
        "price": [500, 1000]
    })

    result = analyze_dataframe(df)

    assert result["missing_values"]["product"] == 1
