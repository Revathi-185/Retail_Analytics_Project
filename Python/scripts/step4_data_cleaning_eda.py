"""
============================================================
STEP 4: Python Data Cleaning & Exploratory Data Analysis
Project: Retail Sales & Customer Insights (Olist Dataset)
============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────
# PATHS
# ─────────────────────────────────────────────
RAW     = r"c:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw"
CLEAN   = r"c:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Cleaned"
CHARTS  = r"c:\Users\Lenovo\Desktop\Retail_Analytics_Project\Python\outputs\charts"

# Chart style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11

print("=" * 60)
print("  STEP 4: DATA CLEANING & EDA")
print("=" * 60)

# ─────────────────────────────────────────────
# SECTION 1: LOAD ALL DATASETS
# ─────────────────────────────────────────────
print("\n📂 Loading all datasets...")

orders    = pd.read_csv(f"{RAW}/olist_orders_dataset.csv")
items     = pd.read_csv(f"{RAW}/olist_order_items_dataset.csv")
customers = pd.read_csv(f"{RAW}/olist_customers_dataset.csv")
products  = pd.read_csv(f"{RAW}/olist_products_dataset.csv")
sellers   = pd.read_csv(f"{RAW}/olist_sellers_dataset.csv")
payments  = pd.read_csv(f"{RAW}/olist_order_payments_dataset.csv")
reviews   = pd.read_csv(f"{RAW}/olist_order_reviews_dataset.csv")
geo       = pd.read_csv(f"{RAW}/olist_geolocation_dataset.csv")
category  = pd.read_csv(f"{RAW}/product_category_name_translation.csv")

print("  ✅ All 9 datasets loaded!")

# ── Clean column names (remove quotes/spaces) ─
for df_temp in [orders, items, customers, products, sellers, payments, reviews, geo, category]:
    df_temp.columns = df_temp.columns.str.strip().str.replace('"', '').str.replace("'", "")
print("  ✅ Column names cleaned!")

# ─────────────────────────────────────────────
# SECTION 2: DATA CLEANING
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  🧹 SECTION 2: DATA CLEANING")
print("=" * 60)

# ── 2A. Fix Date Columns ──────────────────────
print("\n  📅 Converting date columns...")
date_cols = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col], errors='coerce')

print("  ✅ Date columns converted!")

# ── 2B. Remove Duplicate Records ─────────────
print("\n  🔁 Checking duplicates...")
before = len(orders)
orders = orders.drop_duplicates()
print(f"  Orders: {before - len(orders)} duplicates removed")

before = len(items)
items = items.drop_duplicates()
print(f"  Items:  {before - len(items)} duplicates removed")

before = len(customers)
customers = customers.drop_duplicates()
print(f"  Customers: {before - len(customers)} duplicates removed")

# ── 2C. Handle Missing Values ─────────────────
print("\n  ⚠️  Handling missing values...")

# Products - fill missing category with 'unknown'
products['product_category_name'] = products['product_category_name'].fillna('unknown')
products['product_weight_g']      = products['product_weight_g'].fillna(products['product_weight_g'].median())
products['product_length_cm']     = products['product_length_cm'].fillna(products['product_length_cm'].median())
products['product_height_cm']     = products['product_height_cm'].fillna(products['product_height_cm'].median())
products['product_width_cm']      = products['product_width_cm'].fillna(products['product_width_cm'].median())

print("  ✅ Missing values handled!")

# ── 2D. Filter Only Delivered Orders ─────────
print("\n  🚚 Filtering delivered orders for revenue analysis...")
delivered_orders = orders[orders['order_status'] == 'delivered'].copy()
print(f"  ✅ Delivered orders: {len(delivered_orders):,}")

# ── 2E. Calculate Delivery Days ───────────────
print("\n  📦 Calculating delivery times...")
delivered_orders['delivery_days'] = (
    delivered_orders['order_delivered_customer_date'] -
    delivered_orders['order_purchase_timestamp']
).dt.days

delivered_orders['estimated_days'] = (
    delivered_orders['order_estimated_delivery_date'] -
    delivered_orders['order_purchase_timestamp']
).dt.days

delivered_orders['delay_days'] = (
    delivered_orders['order_delivered_customer_date'] -
    delivered_orders['order_estimated_delivery_date']
).dt.days

delivered_orders['is_delayed'] = delivered_orders['delay_days'] > 0

# Remove impossible delivery values
delivered_orders = delivered_orders[delivered_orders['delivery_days'] > 0]
delivered_orders = delivered_orders[delivered_orders['delivery_days'] < 200]
print(f"  ✅ Delivery days calculated!")

# ─────────────────────────────────────────────
# SECTION 3: MERGE DATASETS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  🔗 SECTION 3: MERGING DATASETS")
print("=" * 60)

# Merge: orders + items
df = delivered_orders.merge(items, on='order_id', how='inner')
print(f"  After merging orders + items:    {len(df):,} rows")

# Merge: + customers
df = df.merge(customers, on='customer_id', how='left')
print(f"  After merging + customers:       {len(df):,} rows")

# Merge: + products
df = df.merge(products, on='product_id', how='left')
print(f"  After merging + products:        {len(df):,} rows")

# Merge: + category translation
df = df.merge(category, on='product_category_name', how='left')
df['product_category_name_english'] = df['product_category_name_english'].fillna('other')
print(f"  After merging + categories:      {len(df):,} rows")

# Merge: + payments (sum per order)
pay_summary = payments.groupby('order_id')['payment_value'].sum().reset_index()
pay_summary.columns = ['order_id', 'total_payment']
df = df.merge(pay_summary, on='order_id', how='left')
print(f"  After merging + payments:        {len(df):,} rows")

# Merge: + reviews (avg per order)
rev_summary = reviews.groupby('order_id')['review_score'].mean().reset_index()
df = df.merge(rev_summary, on='order_id', how='left')
print(f"  After merging + reviews:         {len(df):,} rows")

# Calculate revenue per row
df['revenue'] = df['price'] + df['freight_value']

print("\n  ✅ All datasets merged into one master DataFrame!")
print(f"  📊 Master DataFrame shape: {df.shape[0]:,} rows × {df.shape[1]} columns")

# ─────────────────────────────────────────────
# SECTION 4: EDA — BUSINESS INSIGHTS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  📊 SECTION 4: EDA — KEY BUSINESS METRICS")
print("=" * 60)

total_revenue   = df['revenue'].sum()
total_orders    = df['order_id'].nunique()
avg_order_val   = df.groupby('order_id')['revenue'].sum().mean()
total_customers = df['customer_unique_id'].nunique()
avg_review      = df['review_score'].mean()
avg_delivery    = df['delivery_days'].mean()
delayed_pct     = df.groupby('order_id')['is_delayed'].first().mean() * 100

print(f"\n  💰 Total Revenue         : R$ {total_revenue:>15,.2f}")
print(f"  🛒 Total Orders           : {total_orders:>15,}")
print(f"  💳 Avg Order Value        : R$ {avg_order_val:>15,.2f}")
print(f"  👥 Unique Customers       : {total_customers:>15,}")
print(f"  ⭐ Avg Review Score       : {avg_review:>15.2f} / 5.0")
print(f"  📦 Avg Delivery Days      : {avg_delivery:>15.1f} days")
print(f"  ⚠️  Delayed Orders %       : {delayed_pct:>15.1f} %")

# ─────────────────────────────────────────────
# SECTION 5: VISUALIZATIONS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  🎨 SECTION 5: CREATING CHARTS")
print("=" * 60)

# ── Chart 1: Monthly Revenue Trend ───────────
print("\n  📈 Chart 1: Monthly Revenue Trend...")
df['order_month'] = df['order_purchase_timestamp'].dt.to_period('M')
monthly = df.groupby('order_month')['revenue'].sum().reset_index()
monthly['order_month'] = monthly['order_month'].astype(str)

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(monthly['order_month'], monthly['revenue'], marker='o', color='#2196F3', linewidth=2.5)
ax.fill_between(range(len(monthly)), monthly['revenue'], alpha=0.1, color='#2196F3')
ax.set_title('Monthly Revenue Trend (2016–2018)', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Revenue (R$)', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'R$ {x:,.0f}'))
plt.xticks(range(len(monthly)), monthly['order_month'], rotation=45, ha='right')
plt.tight_layout()
plt.savefig(f"{CHARTS}/01_monthly_revenue_trend.png", dpi=150)
plt.close()
print("  ✅ Saved: 01_monthly_revenue_trend.png")

# ── Chart 2: Top 10 Product Categories ───────
print("\n  📦 Chart 2: Top 10 Product Categories by Revenue...")
cat_rev = df.groupby('product_category_name_english')['revenue'].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(cat_rev.index[::-1], cat_rev.values[::-1], color='#4CAF50', edgecolor='white')
ax.set_title('Top 10 Product Categories by Revenue', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Revenue (R$)', fontsize=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'R$ {x:,.0f}'))
for bar, val in zip(bars, cat_rev.values[::-1]):
    ax.text(val + 500, bar.get_y() + bar.get_height()/2,
            f'R$ {val:,.0f}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig(f"{CHARTS}/02_top_categories_revenue.png", dpi=150)
plt.close()
print("  ✅ Saved: 02_top_categories_revenue.png")

# ── Chart 3: Revenue by Customer State ────────
print("\n  🗺️  Chart 3: Revenue by State (Top 10)...")
state_rev = df.groupby('customer_state')['revenue'].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(state_rev.index, state_rev.values, color='#FF9800', edgecolor='white')
ax.set_title('Top 10 States by Revenue', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('State', fontsize=12)
ax.set_ylabel('Revenue (R$)', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'R$ {x:,.0f}'))
for bar, val in zip(bars, state_rev.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10000,
            f'R$ {val/1e6:.1f}M', ha='center', fontsize=9)
plt.tight_layout()
plt.savefig(f"{CHARTS}/03_revenue_by_state.png", dpi=150)
plt.close()
print("  ✅ Saved: 03_revenue_by_state.png")

# ── Chart 4: Review Score Distribution ────────
print("\n  ⭐ Chart 4: Review Score Distribution...")
rev_dist = reviews['review_score'].value_counts().sort_index()
colors = ['#F44336', '#FF9800', '#FFC107', '#8BC34A', '#4CAF50']

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(rev_dist.index, rev_dist.values, color=colors, edgecolor='white', width=0.6)
ax.set_title('Customer Review Score Distribution', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Review Score (1=Worst, 5=Best)', fontsize=12)
ax.set_ylabel('Number of Reviews', fontsize=12)
ax.set_xticks([1, 2, 3, 4, 5])
ax.set_xticklabels(['1 ⭐', '2 ⭐⭐', '3 ⭐⭐⭐', '4 ⭐⭐⭐⭐', '5 ⭐⭐⭐⭐⭐'])
for bar, val in zip(bars, rev_dist.values):
    pct = val / rev_dist.sum() * 100
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
            f'{val:,}\n({pct:.1f}%)', ha='center', fontsize=10)
plt.tight_layout()
plt.savefig(f"{CHARTS}/04_review_score_distribution.png", dpi=150)
plt.close()
print("  ✅ Saved: 04_review_score_distribution.png")

# ── Chart 5: Delivery Days Distribution ───────
print("\n  📦 Chart 5: Delivery Days Distribution...")
delivery_data = delivered_orders['delivery_days'].dropna()
delivery_data = delivery_data[(delivery_data > 0) & (delivery_data < 100)]

fig, ax = plt.subplots(figsize=(12, 6))
ax.hist(delivery_data, bins=40, color='#9C27B0', edgecolor='white', alpha=0.8)
ax.axvline(delivery_data.mean(), color='red', linestyle='--', linewidth=2,
           label=f'Avg: {delivery_data.mean():.1f} days')
ax.axvline(delivery_data.median(), color='orange', linestyle='--', linewidth=2,
           label=f'Median: {delivery_data.median():.1f} days')
ax.set_title('Order Delivery Time Distribution', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Delivery Days', fontsize=12)
ax.set_ylabel('Number of Orders', fontsize=12)
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig(f"{CHARTS}/05_delivery_days_distribution.png", dpi=150)
plt.close()
print("  ✅ Saved: 05_delivery_days_distribution.png")

# ── Chart 6: Payment Type Distribution ────────
print("\n  💳 Chart 6: Payment Type Distribution...")
pay_type = payments['payment_type'].value_counts()

fig, ax = plt.subplots(figsize=(8, 8))
colors_pie = ['#2196F3', '#FF9800', '#4CAF50', '#F44336']
wedges, texts, autotexts = ax.pie(
    pay_type.values, labels=pay_type.index,
    autopct='%1.1f%%', colors=colors_pie,
    startangle=90, pctdistance=0.8
)
for text in autotexts:
    text.set_fontsize(12)
    text.set_fontweight('bold')
ax.set_title('Payment Type Distribution', fontsize=16, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(f"{CHARTS}/06_payment_type_distribution.png", dpi=150)
plt.close()
print("  ✅ Saved: 06_payment_type_distribution.png")

# ─────────────────────────────────────────────
# SECTION 6: EXPORT CLEANED DATA
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  💾 SECTION 6: EXPORTING CLEANED DATA")
print("=" * 60)

# Main master dataset
df.to_csv(f"{CLEAN}/master_dataset.csv", index=False)
print(f"  ✅ master_dataset.csv      — {len(df):,} rows")

# Clean orders only
orders_clean = orders[['order_id','customer_id','order_status',
                        'order_purchase_timestamp',
                        'order_delivered_customer_date',
                        'order_estimated_delivery_date']].copy()
orders_clean.to_csv(f"{CLEAN}/orders_clean.csv", index=False)
print(f"  ✅ orders_clean.csv        — {len(orders_clean):,} rows")

# Monthly summary
monthly.columns = ['month', 'revenue']
monthly.to_csv(f"{CLEAN}/monthly_revenue.csv", index=False)
print(f"  ✅ monthly_revenue.csv     — {len(monthly):,} rows")

# Category summary
cat_summary = df.groupby('product_category_name_english').agg(
    total_revenue=('revenue', 'sum'),
    total_orders=('order_id', 'nunique'),
    avg_price=('price', 'mean')
).reset_index().sort_values('total_revenue', ascending=False)
cat_summary.to_csv(f"{CLEAN}/category_summary.csv", index=False)
print(f"  ✅ category_summary.csv    — {len(cat_summary):,} rows")

# State summary
state_summary = df.groupby('customer_state').agg(
    total_revenue=('revenue', 'sum'),
    total_orders=('order_id', 'nunique'),
    total_customers=('customer_unique_id', 'nunique')
).reset_index().sort_values('total_revenue', ascending=False)
state_summary.to_csv(f"{CLEAN}/state_summary.csv", index=False)
print(f"  ✅ state_summary.csv       — {len(state_summary):,} rows")

# ─────────────────────────────────────────────
# FINAL SUMMARY
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  ✅ STEP 4 COMPLETE!")
print("=" * 60)
print(f"""
  KEY BUSINESS INSIGHTS DISCOVERED:
  ──────────────────────────────────
  💰 Total Revenue    : R$ {total_revenue:>12,.2f}
  🛒 Total Orders     : {total_orders:>12,}
  💳 Avg Order Value  : R$ {avg_order_val:>12,.2f}
  👥 Unique Customers : {total_customers:>12,}
  ⭐ Avg Review Score : {avg_review:>12.2f} / 5.0
  📦 Avg Delivery     : {avg_delivery:>12.1f} days
  ⚠️  Delayed Orders  : {delayed_pct:>12.1f} %

  📊 6 Charts saved to Python/outputs/charts/
  💾 5 Clean CSV files saved to Dataset/Cleaned/

  Next Step → SQL Server Analysis!
""")

