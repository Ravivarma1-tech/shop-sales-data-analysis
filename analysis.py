"""
Shop Sales & UPI Payment Analysis
Author: Ravivarma Pesingi

A beginner-friendly data analysis project using Python and pandas.
It studies sample shop transactions from Rajanagaram: which payment
methods customers use, when QR payments fail, and which hours and
product categories earn the most.

Note: the dataset is sample data created for learning, clearly
labelled as such. Replace data/sample_transactions.csv with real
shop data to reuse the same analysis.
"""

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent
DATA = BASE / "data" / "sample_transactions.csv"
OUT = BASE / "output"
OUT.mkdir(parents=True, exist_ok=True)


def make_sample_data(rows: int = 1200, seed: int = 42) -> pd.DataFrame:
    """Create realistic sample shop transactions for learning."""
    rng = np.random.default_rng(seed)
    shops = ["Kirana Store", "Tiffin Hotel", "Tea Stall", "Medical Shop", "Mobile Shop"]
    categories = ["Groceries", "Food", "Drinks", "Medicine", "Recharge", "Snacks"]
    methods = ["UPI QR", "Cash", "Card"]
    dates = pd.date_range("2026-11-01", periods=45, freq="D")

    df = pd.DataFrame(
        {
            "date": rng.choice(dates, rows),
            "hour": rng.choice(range(7, 22), rows, p=[.04,.06,.08,.07,.06,.08,.10,.09,.07,.05,.05,.06,.07,.06,.06]),
            "shop_type": rng.choice(shops, rows),
            "category": rng.choice(categories, rows),
            "payment_method": rng.choice(methods, rows, p=[0.62, 0.30, 0.08]),
            "amount_inr": rng.integers(20, 1200, rows),
        }
    )
    # QR payments sometimes fail to scan (damaged QR, poor internet, camera)
    df["qr_scan_failed"] = np.where(
        df["payment_method"] == "UPI QR", rng.random(rows) < 0.09, False
    )
    df = df.sort_values(["date", "hour"]).reset_index(drop=True)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA, index=False)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates().copy()
    df["date"] = pd.to_datetime(df["date"])
    df["amount_inr"] = pd.to_numeric(df["amount_inr"], errors="coerce")
    df = df.dropna(subset=["amount_inr"])
    df = df[df["amount_inr"] > 0]
    return df


def analyse(df: pd.DataFrame) -> str:
    total_sales = df["amount_inr"].sum()
    total_txn = len(df)
    upi = df[df["payment_method"] == "UPI QR"]
    failed = upi[upi["qr_scan_failed"]]
    fail_rate = 100 * len(failed) / max(len(upi), 1)
    lost_sales = failed["amount_inr"].sum()

    by_method = df.groupby("payment_method")["amount_inr"].agg(["count", "sum"])
    by_category = df.groupby("category")["amount_inr"].sum().sort_values(ascending=False)
    by_hour = df.groupby("hour")["amount_inr"].sum()
    peak_hour = int(by_hour.idxmax())

    # Charts
    by_method["sum"].plot(kind="bar", title="Sales by payment method (INR)")
    plt.tight_layout(); plt.savefig(OUT / "sales_by_payment_method.png"); plt.close()

    by_category.plot(kind="bar", title="Sales by category (INR)")
    plt.tight_layout(); plt.savefig(OUT / "sales_by_category.png"); plt.close()

    by_hour.plot(kind="line", marker="o", title="Sales by hour of day (INR)")
    plt.tight_layout(); plt.savefig(OUT / "sales_by_hour.png"); plt.close()

    report = f"""# Shop Sales & UPI Payment Analysis — Findings

Sample data: {total_txn} transactions over 45 days (learning dataset).

## Key numbers
- Total sales: Rs {total_sales:,.0f}
- Average bill: Rs {df['amount_inr'].mean():,.0f}
- UPI QR share: {100*len(upi)/total_txn:.1f}% of transactions
- QR scan failures: {len(failed)} of {len(upi)} UPI payments ({fail_rate:.1f}%)
- Sales at risk from failed QR scans: Rs {lost_sales:,.0f}
- Peak sales hour: {peak_hour}:00
- Top category: {by_category.index[0]} (Rs {by_category.iloc[0]:,.0f})

## What this means
1. UPI QR is the main payment method, so a failed scan directly
   blocks sales. Even a {fail_rate:.0f}% failure rate puts
   Rs {lost_sales:,.0f} of sales at risk in 45 days for these shops.
2. A short parallel code beside the QR (type the code instead of
   scanning) is one backup for exactly these failed payments.
3. Shops earn most around {peak_hour}:00, so queues and scan
   retries hurt most at that hour.

## Tools used
Python, pandas, NumPy, Matplotlib. Data cleaning, grouping,
aggregation and visualisation.
"""
    (OUT / "findings.md").write_text(report)
    return report


if __name__ == "__main__":
    data = make_sample_data() if not DATA.exists() else pd.read_csv(DATA)
    print(analyse(clean(data)))
