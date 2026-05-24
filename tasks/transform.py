import pandas as pd
import os

def transform_sales_data(input_path: str) -> str:
    """Transform: Clean, enrich and aggregate sales data."""
    print("  [TRANSFORM] Cleaning and enriching data...")

    df = pd.read_csv(input_path)
    raw_count = len(df)

    # Filter only completed sales
    df = df[df["status"] == "complete"].copy()

    # Add derived columns
    df["sale_date"]    = pd.to_datetime(df["sale_date"])
    df["month"]        = df["sale_date"].dt.month
    df["quarter"]      = df["sale_date"].dt.quarter
    df["revenue_band"] = pd.cut(df["revenue"],
                                bins=[0, 500, 2000, 10000, float("inf")],
                                labels=["Low", "Medium", "High", "Premium"])

    # Aggregate by region and product
    summary = df.groupby(["region", "product"]).agg(
        total_revenue  = ("revenue",  "sum"),
        total_orders   = ("sale_id",  "count"),
        avg_order_value= ("revenue",  "mean"),
        total_units    = ("quantity", "sum")
    ).reset_index().round(2)

    os.makedirs("data/processed", exist_ok=True)
    out_path = "data/processed/sales_summary.csv"
    summary.to_csv(out_path, index=False)

    print(f"  [TRANSFORM] Done — {raw_count} raw → {len(df)} clean → {len(summary)} summary rows")
    return out_path