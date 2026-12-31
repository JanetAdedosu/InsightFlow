
import pandas as pd


def analyze_dataframe(df: pd.DataFrame):

    # Basic dataset information
    result = {
        "total_rows": int(len(df)),
        "total_columns": int(len(df.columns)),
        "missing_values": {
            key: int(value)
            for key, value in df.isnull().sum().items()
        },
        "numeric_summary": (
            df.describe().to_dict()
        )
    }

    # Calculate revenue if quantity and price exist
    if {"quantity", "price"}.issubset(df.columns):

        quantity = pd.to_numeric(
            df["quantity"], errors="coerce"
        )
        price = pd.to_numeric(
            df["price"], errors="coerce"
        )

        revenue = quantity * price

        result["total_revenue"] = round(
            float(revenue.sum()), 2
        )

        result["total_units_sold"] = int(
            quantity.sum()
        )

        # Revenue by product
        if "product" in df.columns:
            product_revenue = (
                pd.DataFrame({
                    "product": df["product"],
                    "revenue": revenue
                })
                .dropna(subset=["revenue"])
                .groupby("product")["revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            result["revenue_by_product"] = {
                str(key): round(float(value), 2)
                for key, value in product_revenue.items()
            }

            if not product_revenue.empty:
                result["best_selling_product"] = str(
                    product_revenue.idxmax()
                )

    return result
