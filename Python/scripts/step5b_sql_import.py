"""
STEP 5B (Fixed): Import CSV data into SQL Server using Python
Uses pyodbc + pandas — handles quoted CSV files perfectly!
"""

import pandas as pd
import pyodbc
import numpy as np
import warnings
warnings.filterwarnings('ignore')

RAW = r"C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw"

# ── Connect to SQL Server ─────────────────────────────────
print("Connecting to SQL Server...")
conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=RADHAMAHESH123\\SQLEXPRESS;"
    "DATABASE=OlistRetailDB;"
    "Trusted_Connection=yes;"
)
cursor = conn.cursor()
conn.autocommit = True
print("✅ Connected to OlistRetailDB!")

# ── Clear all tables in correct order (child first) ───────
print("\nClearing existing data...")
clear_order = ['reviews','payments','order_items','orders',
               'customers','sellers','products','category_translation']
for t in clear_order:
    cursor.execute(f"DELETE FROM {t}")
    print(f"  Cleared {t}")
print("✅ All tables cleared!")

# ── Helper: fast bulk insert ──────────────────────────────
def load_table(table_name, csv_file, date_cols=None, chunksize=1000):
    print(f"\nLoading {table_name}...")
    
    # Read CSV
    df = pd.read_csv(f"{RAW}/{csv_file}", low_memory=False)
    
    # Clean column names
    df.columns = df.columns.str.strip().str.replace('"','').str.replace("'",'')
    
    # Parse date columns
    if date_cols:
        for col in date_cols:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')
    
    # Replace NaN with None (SQL NULL)
    df = df.where(pd.notnull(df), None)
    
    # Fix datetime columns — convert NaT/invalid to None
    if date_cols:
        for col in date_cols:
            if col in df.columns:
                def safe_date(x):
                    if x is None or x == '' or str(x) == 'nan' or str(x) == 'NaT':
                        return None
                    try:
                        import datetime
                        if hasattr(x, 'to_pydatetime'):
                            dt = x.to_pydatetime()
                            # SQL Server DATETIME range: 1753-01-01 to 9999-12-31
                            if dt.year < 1753 or dt.year > 9999:
                                return None
                            return dt
                        return None
                    except:
                        return None
                df[col] = df[col].apply(safe_date)
    
    # Insert in chunks
    total = 0
    cols = ','.join(df.columns)
    placeholders = ','.join(['?' for _ in df.columns])
    sql = f"INSERT INTO {table_name} ({cols}) VALUES ({placeholders})"
    
    for i in range(0, len(df), chunksize):
        chunk = df.iloc[i:i+chunksize]
        rows = [tuple(None if (v is not None and str(v) in ('nan','NaT','<NA>')) else v for v in row) for row in chunk.values]
        cursor.executemany(sql, rows)
        total += len(rows)
        if total % 10000 == 0:
            print(f"  ...{total:,} rows inserted")
    
    print(f"  ✅ {table_name}: {total:,} rows loaded!")
    return total

# ── Load All Tables ───────────────────────────────────────
load_table("customers",    "olist_customers_dataset.csv")

load_table("orders",       "olist_orders_dataset.csv",
           date_cols=['order_purchase_timestamp','order_approved_at',
                      'order_delivered_carrier_date',
                      'order_delivered_customer_date',
                      'order_estimated_delivery_date'])

load_table("products",     "olist_products_dataset.csv")

load_table("sellers",      "olist_sellers_dataset.csv")

load_table("order_items",  "olist_order_items_dataset.csv",
           date_cols=['shipping_limit_date'])

load_table("payments",     "olist_order_payments_dataset.csv")

load_table("reviews",      "olist_order_reviews_dataset.csv",
           date_cols=['review_creation_date','review_answer_timestamp'])

load_table("category_translation", "product_category_name_translation.csv")

# ── Verify ────────────────────────────────────────────────
print("\n=== VERIFICATION ===")
tables = ['customers','orders','products','sellers',
          'order_items','payments','reviews','category_translation']
for t in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {t}")
    count = cursor.fetchone()[0]
    print(f"  {t:<30} {count:>8,} rows")

conn.close()
print("\n✅ ALL DATA LOADED INTO SQL SERVER!")
print("Next: Open step5c_business_queries.sql in SSMS and run it!")

