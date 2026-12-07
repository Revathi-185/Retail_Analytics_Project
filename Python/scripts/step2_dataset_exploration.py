"""
============================================================
STEP 2: Dataset Understanding & Exploration
Project: Retail Sales & Customer Insights (Olist Dataset)
Author: Data Analytics Project
============================================================

PURPOSE:
    This script reads all 9 CSV files from the Dataset/Raw folder
    and produces a full exploration report:
      - Shape (rows & columns)
      - Column names and data types
      - Missing values (count and %)
      - Duplicate records
      - Sample data (first 3 rows)
      - Primary key candidates

NOTE: Original files are NOT modified. Read-only mode.
============================================================
"""

import pandas as pd
import numpy as np
import os
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────
RAW_PATH = r"c:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw"
REPORT_PATH = r"c:\Users\Lenovo\Desktop\Retail_Analytics_Project\Documentation"

# All 9 dataset files with friendly names
DATASETS = {
    "Orders":              "olist_orders_dataset.csv",
    "Order Items":         "olist_order_items_dataset.csv",
    "Customers":           "olist_customers_dataset.csv",
    "Products":            "olist_products_dataset.csv",
    "Sellers":             "olist_sellers_dataset.csv",
    "Payments":            "olist_order_payments_dataset.csv",
    "Reviews":             "olist_order_reviews_dataset.csv",
    "Geolocation":         "olist_geolocation_dataset.csv",
    "Category Translation":"product_category_name_translation.csv",
}

# Known primary key columns for each dataset
PRIMARY_KEYS = {
    "Orders":               "order_id",
    "Order Items":          ["order_id", "order_item_id"],
    "Customers":            "customer_id",
    "Products":             "product_id",
    "Sellers":              "seller_id",
    "Payments":             ["order_id", "payment_sequential"],
    "Reviews":              "review_id",
    "Geolocation":          "geolocation_zip_code_prefix",
    "Category Translation": "product_category_name",
}

separator = "=" * 70

# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────

def section(title):
    print(f"\n{separator}")
    print(f"  {title}")
    print(separator)

def subsection(title):
    print(f"\n  {'─'*60}")
    print(f"  {title}")
    print(f"  {'─'*60}")

def explore_dataset(name, filename):
    """Full exploration of a single CSV file."""
    filepath = os.path.join(RAW_PATH, filename)

    section(f"📂 {name.upper()}  |  {filename}")

    # ── Load ──────────────────────────────────
    df = pd.read_csv(filepath, low_memory=False)
    rows, cols = df.shape

    # ── Basic Info ────────────────────────────
    print(f"\n  ✅ Loaded successfully")
    print(f"  📏 Shape          : {rows:,} rows  x  {cols} columns")
    print(f"  💾 File size      : {os.path.getsize(filepath)/1024/1024:.2f} MB")

    # ── Column Names & Data Types ─────────────
    subsection("COLUMNS & DATA TYPES")
    dtype_df = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type":   df.dtypes.values,
        "Non-Null Count": df.notnull().sum().values,
        "Sample Value": [str(df[c].dropna().iloc[0])[:40] if len(df[c].dropna()) > 0 else "N/A"
                         for c in df.columns]
    })
    print(dtype_df.to_string(index=False))

    # ── Missing Values ────────────────────────
    subsection("MISSING VALUES")
    missing = df.isnull().sum()
    missing_pct = (missing / rows * 100).round(2)
    missing_df = pd.DataFrame({
        "Column": missing.index,
        "Missing Count": missing.values,
        "Missing %": missing_pct.values
    })
    missing_df = missing_df[missing_df["Missing Count"] > 0]

    if missing_df.empty:
        print("  ✅ No missing values found!")
    else:
        print(f"  ⚠️  {len(missing_df)} column(s) have missing values:\n")
        print(missing_df.to_string(index=False))

    # ── Duplicate Records ─────────────────────
    subsection("DUPLICATE RECORDS")
    dup_count = df.duplicated().sum()
    if dup_count == 0:
        print("  ✅ No duplicate rows found!")
    else:
        print(f"  ⚠️  {dup_count:,} duplicate rows found ({dup_count/rows*100:.2f}%)")

    # ── Primary Key Check ─────────────────────
    subsection("PRIMARY KEY CHECK")
    pk = PRIMARY_KEYS.get(name)
    if pk:
        if isinstance(pk, list):
            pk_dupes = df.duplicated(subset=pk).sum()
            print(f"  🔑 Composite Key  : {pk}")
            print(f"     Duplicate keys : {pk_dupes:,}  {'✅ Unique' if pk_dupes == 0 else '⚠️  NOT unique'}")
        else:
            if pk in df.columns:
                pk_dupes = df[pk].duplicated().sum()
                pk_nulls = df[pk].isnull().sum()
                print(f"  🔑 Primary Key    : {pk}")
                print(f"     Duplicate keys : {pk_dupes:,}  {'✅ Unique' if pk_dupes == 0 else '⚠️  NOT unique'}")
                print(f"     Null keys      : {pk_nulls:,}  {'✅ None' if pk_nulls == 0 else '⚠️  Has nulls'}")
            else:
                print(f"  ❓ Expected key '{pk}' not found in columns.")

    # ── Value Ranges for key numeric columns ──
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if num_cols:
        subsection("NUMERIC COLUMN RANGES")
        stats = df[num_cols].describe().loc[['min', 'max', 'mean']].round(2)
        print(stats.to_string())

    # ── Sample Data ────────────────────────────
    subsection("SAMPLE DATA (First 3 rows)")
    print(df.head(3).to_string(index=False))

    print()
    return df


# ─────────────────────────────────────────────
# MAIN EXPLORATION LOOP
# ─────────────────────────────────────────────

print("\n" + "🔍 " * 20)
print("  RETAIL ANALYTICS PROJECT — STEP 2: DATASET EXPLORATION")
print("  Olist Brazilian E-Commerce Dataset")
print("🔍 " * 20)

all_dfs = {}
summary_rows = []

for name, filename in DATASETS.items():
    df = explore_dataset(name, filename)
    all_dfs[name] = df

    rows, cols = df.shape
    missing_total = df.isnull().sum().sum()
    dup_total = df.duplicated().sum()
    summary_rows.append({
        "Dataset":         name,
        "Filename":        filename,
        "Rows":            f"{rows:,}",
        "Columns":         cols,
        "Missing Values":  missing_total,
        "Duplicates":      dup_total,
    })


# ─────────────────────────────────────────────
# MASTER SUMMARY TABLE
# ─────────────────────────────────────────────
section("📊 MASTER SUMMARY — ALL DATASETS")
summary_df = pd.DataFrame(summary_rows)
print("\n" + summary_df.to_string(index=False))


# ─────────────────────────────────────────────
# RELATIONSHIP MAP
# ─────────────────────────────────────────────
section("🔗 DATASET RELATIONSHIPS (Foreign Keys)")
print("""
  orders.order_id         ──→  order_items.order_id
  orders.order_id         ──→  payments.order_id
  orders.order_id         ──→  reviews.order_id
  orders.customer_id      ──→  customers.customer_id
  order_items.product_id  ──→  products.product_id
  order_items.seller_id   ──→  sellers.seller_id
  products.category_name  ──→  category_translation.product_category_name
  customers.zip_code      ──→  geolocation.geolocation_zip_code_prefix
  sellers.zip_code        ──→  geolocation.geolocation_zip_code_prefix
""")


# ─────────────────────────────────────────────
# ORDERS DATASET — DEEPER LOOK
# ─────────────────────────────────────────────
section("📋 ORDERS DATASET — ORDER STATUS DISTRIBUTION")
orders = all_dfs["Orders"]
print("\n  Order Status Counts:")
status_counts = orders['order_status'].value_counts()
for status, count in status_counts.items():
    pct = count / len(orders) * 100
    bar = "█" * int(pct / 2)
    print(f"  {status:<25} {count:>7,}  ({pct:5.1f}%)  {bar}")


# ─────────────────────────────────────────────
# PAYMENTS — PAYMENT TYPE BREAKDOWN
# ─────────────────────────────────────────────
section("💳 PAYMENTS DATASET — PAYMENT TYPE DISTRIBUTION")
payments = all_dfs["Payments"]
print("\n  Payment Type Counts:")
pay_counts = payments['payment_type'].value_counts()
for ptype, count in pay_counts.items():
    pct = count / len(payments) * 100
    bar = "█" * int(pct / 2)
    print(f"  {ptype:<25} {count:>7,}  ({pct:5.1f}%)  {bar}")


# ─────────────────────────────────────────────
# REVIEWS — SCORE DISTRIBUTION
# ─────────────────────────────────────────────
section("⭐ REVIEWS DATASET — REVIEW SCORE DISTRIBUTION")
reviews = all_dfs["Reviews"]
print("\n  Review Score Counts:")
score_counts = reviews['review_score'].value_counts().sort_index()
for score, count in score_counts.items():
    pct = count / len(reviews) * 100
    stars = "⭐" * int(score)
    bar = "█" * int(pct / 2)
    print(f"  Score {int(score)} {stars:<15} {count:>7,}  ({pct:5.1f}%)  {bar}")


# ─────────────────────────────────────────────
# CUSTOMERS — TOP STATES
# ─────────────────────────────────────────────
section("🗺️  CUSTOMERS DATASET — TOP 10 STATES BY CUSTOMER COUNT")
customers = all_dfs["Customers"]
print("\n  Top 10 States:")
top_states = customers['customer_state'].value_counts().head(10)
for state, count in top_states.items():
    pct = count / len(customers) * 100
    bar = "█" * int(pct / 2)
    print(f"  {state:<10} {count:>7,}  ({pct:5.1f}%)  {bar}")


# ─────────────────────────────────────────────
# DATE RANGE IN ORDERS
# ─────────────────────────────────────────────
section("📅 DATASET DATE RANGE")
orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'], errors='coerce')
min_date = orders['order_purchase_timestamp'].min()
max_date = orders['order_purchase_timestamp'].max()
date_range = (max_date - min_date).days
print(f"\n  📅 Earliest Order  : {min_date.strftime('%d %B %Y')}")
print(f"  📅 Latest Order    : {max_date.strftime('%d %B %Y')}")
print(f"  📅 Total Date Span : {date_range} days ({date_range//30} months approx.)")


# ─────────────────────────────────────────────
# SAVE REPORT TO FILE
# ─────────────────────────────────────────────
report_path = os.path.join(REPORT_PATH, "dataset_summary.txt")
import sys
original_stdout = sys.stdout

print(f"\n\n{separator}")
print("  ✅ EXPLORATION COMPLETE!")
print(f"  All datasets explored successfully.")
print(f"  Next Step: STEP 3 — Excel Data Exploration")
print(separator)

