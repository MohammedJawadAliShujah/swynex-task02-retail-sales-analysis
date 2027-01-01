"""
Swynex Technologies - Data Analyst Internship (Curriculum V2 / Task 02)
Reproducible Pipeline: Cleaning, Validation, and Retail Profitability Analysis
"""

import pandas as pd
import numpy as np


def run_pipeline(raw_path="retail-sales-raw.csv"):
    # 1. Load raw synthetic input
    raw = pd.read_csv(raw_path)

    # 2. Deduplicate on order_id (525 -> 500 unique orders)
    df_dedup = raw.drop_duplicates(subset=["order_id"], keep="first").copy()

    # 3. Standardize region and category text
    df_dedup["region"] = df_dedup["region"].astype(str).str.strip().str.title()
    df_dedup["category"] = df_dedup["category"].astype(str).str.strip().str.title()

    # 4. Validate date and numeric constraints (500 -> 483 valid orders)
    df_dedup["parsed_date"] = pd.to_datetime(df_dedup["date"], errors="coerce")
    valid_mask = (
        df_dedup["parsed_date"].notna()
        & df_dedup["unit_price"].notna()
        & (df_dedup["unit_price"] > 0)
        & df_dedup["unit_cost"].notna()
        & (df_dedup["unit_cost"] > 0)
        & df_dedup["quantity"].notna()
        & (df_dedup["quantity"] > 0)
        & df_dedup["returned"].isin([0, 1])
    )

    df_clean = df_dedup[valid_mask].copy()
    df_clean["month"] = df_clean["parsed_date"].dt.strftime("%Y-%m")
    df_clean["line_sales"] = np.where(
        df_clean["returned"] == 0, df_clean["quantity"] * df_clean["unit_price"], 0.0
    )
    df_clean["line_cost"] = np.where(
        df_clean["returned"] == 0, df_clean["quantity"] * df_clean["unit_cost"], 0.0
    )
    df_clean["line_profit"] = df_clean["line_sales"] - df_clean["line_cost"]

    df_clean.to_csv("retail-sales-cleaned.csv", index=False)

    # 5. Print portfolio reconciliation summary
    total_valid = len(df_clean)
    total_returned = int((df_clean["returned"] == 1).sum())
    net_sales = df_clean["line_sales"].sum()
    gross_profit = df_clean["line_profit"].sum()
    margin_pct = (gross_profit / net_sales) * 100
    return_rate = (total_returned / total_valid) * 100

    print(f"Valid Orders: {total_valid} | Returned: {total_returned} ({return_rate:.2f}%)")
    print(f"Net Sales: {net_sales:,.2f} | Gross Profit: {gross_profit:,.2f} | Margin: {margin_pct:.2f}%")


if __name__ == "__main__":
    run_pipeline()
