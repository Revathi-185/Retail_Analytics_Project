# 🛒 Retail Sales & Customer Insights – End-to-End Data Analytics Project

![Project Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Tools](https://img.shields.io/badge/Tools-Excel%20%7C%20Python%20%7C%20SQL%20%7C%20Power%20BI-blue)
![Dataset](https://img.shields.io/badge/Dataset-Olist%20Brazilian%20E--Commerce-green)

---

## 📌 Project Overview

A complete end-to-end Data Analytics project analyzing retail e-commerce data from Brazil's largest department store marketplace **Olist**. This project demonstrates real-world skills in data engineering, analysis, and visualization across four industry-standard tools.

---

## 🎯 Business Problem

Olist wants to understand:
- How is revenue trending over time?
- Which product categories generate the most sales?
- Where are the customers located?
- How satisfied are customers (review scores)?
- Are deliveries being made on time?
- Who are the top-performing customers and sellers?

---

## 🗃️ Dataset

**Source:** [Brazilian E-Commerce Public Dataset by Olist – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

| File | Description |
|------|-------------|
| olist_orders_dataset.csv | Order information |
| olist_order_items_dataset.csv | Items in each order |
| olist_customers_dataset.csv | Customer details |
| olist_products_dataset.csv | Product catalog |
| olist_sellers_dataset.csv | Seller information |
| olist_order_payments_dataset.csv | Payment methods |
| olist_order_reviews_dataset.csv | Customer reviews |
| olist_geolocation_dataset.csv | ZIP-level location data |
| product_category_name_translation.csv | Category name (PT → EN) |

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| **Microsoft Excel** | Data exploration, pivot tables, initial analysis |
| **Python (Pandas, NumPy, Matplotlib, Seaborn)** | Data cleaning, EDA, visualizations |
| **SQL Server** | Database design, business queries, advanced analytics |
| **Power BI** | Interactive dashboard and business reporting |

---

## 📂 Project Structure

```
Retail_Analytics_Project/
├── Dataset/
│   ├── Raw/          ← Original CSV files from Kaggle
│   └── Cleaned/      ← Processed files ready for SQL & Power BI
├── Excel/            ← Excel workbook with pivot analysis
├── Python/
│   ├── notebooks/    ← Jupyter notebooks for EDA
│   ├── scripts/      ← Python .py scripts
│   └── outputs/
│       └── charts/   ← Exported visualizations
├── SQL/
│   ├── scripts/      ← SQL scripts (DDL + queries)
│   └── results/      ← Query output screenshots
├── PowerBI/          ← .pbix dashboard file
├── Reports/          ← Final business insights report
├── Documentation/    ← Project notes and learning docs
└── README.md
```

---

## 🔄 Project Workflow

```
Raw Data (CSV)
    ↓
Excel (Explore & Understand)
    ↓
Python (Clean & Analyze)
    ↓
SQL Server (Database & Business Queries)
    ↓
Power BI (Interactive Dashboard)
    ↓
Business Insights Report
```

---

## 📊 Dashboard Pages

1. **Executive Overview** – 5 KPI Cards (Total Revenue, Total Customers, Total Orders, Avg Order Value, Avg Review Score), Monthly Revenue Trend, Revenue by Category
2. **Sales Analysis** – Interactive Year Slicer, Payment Methods Donut Chart, Orders by Category (using `CROSSFILTER` DAX), Orders over Time
3. **Customer Analysis** – Customer & Review KPIs, Customers by State, 1–5 Star Review Score Distribution
4. **Delivery Analysis** – Avg Delivery Days & Delivery Rate % KPIs, Avg Delivery Days by State, On-Time vs. Delayed Delivery Status Donut

---

## 🔍 Key Findings

- **Total Revenue:** **R$ 15.84M** (all orders) | **R$ 15.42M** (delivered orders — Python: R$ 15,415,798.00 / SQL: R$ 15,419,773.75)
- **Total Orders & Delivery Rate:** **99,441** total orders with **97.02%** successfully delivered (**96,478** delivered; **625** canceled)
- **Average Order Value (AOV):** **R$ 159.33** (all orders) | **R$ 159.82** (delivered)
- **Peak Sales Month:** **November 2017** at **R$ 1,153,120.86** (+53.5% MoM Black Friday surge)
- **Top Categories:** **#1 Revenue:** `health_beauty` (R$ 1,412,089.53) | **#1 Order Volume:** `bed_bath_table` (9,270 delivered orders)
- **Top States:** `SP`, `RJ`, and `MG` generate **~62.5%** of total delivered revenue (`SP` alone: R$ 5.77M)
- **Payment Mix:** **Credit Card** dominates at **78.34%** (R$ 12.54M), followed by **Boleto** at **17.92%** (R$ 2.87M)
- **Customer Retention Gap:** Only **3.12%** of unique customers (**2,997 / 96,096**) are repeat buyers
- **Delivery Impact on Reviews:** Average review score is **4.09 / 5.0**, dropping from **4.29** (on-time) to **2.57** (delayed deliveries); North states (`RR` 29.0d, `AP` 26.7d, `AM` 26.0d) average 3× longer than `SP` (8.3d)

📄 Full analysis & recommendations: [Reports/Business_Insights_Report.md](Reports/Business_Insights_Report.md)

---

## 🚀 How to Run This Project

### Prerequisites
- Microsoft Excel (2016 or later)
- Python 3.8+ with libraries: `pandas numpy matplotlib seaborn jupyter`
- SQL Server 2019+ and SSMS
- Power BI Desktop (free)

### Steps
1. Download the dataset from Kaggle and place the 9 CSVs in `Dataset/Raw/`
2. Open [Excel/Olist_Excel_Analysis.xlsx](Excel/Olist_Excel_Analysis.xlsx) for initial exploration and pivot tables
3. Run Python scripts from `Python/scripts/`:
   - `step2_dataset_exploration.py` (dataset audit)
   - `step4_data_cleaning_eda.py` (cleaning, EDA, 6 charts in `Python/outputs/charts/`, 5 CSVs in `Dataset/Cleaned/`)
4. Set up SQL Server (`OlistRetailDB`) and run analysis queries:
   - Execute `SQL/scripts/step5a_create_database.sql`
   - Run `Python/scripts/step5b_sql_import.py` to load all 8 tables
   - Execute `SQL/scripts/step5c_business_queries.sql` for the 10 business queries
5. Open [PowerBI/Retail_Dashboard.pbix](PowerBI/Retail_Dashboard.pbix) in Power BI Desktop
6. Review [Reports/Business_Insights_Report.md](Reports/Business_Insights_Report.md) for executive takeaways and recommendations

---

## 👤 Author

**[Golla Revathi]**
- 📧 Email: gollarevathi22@gmail.com
- 💼 LinkedIn: linkedin.com/in/revathi-golla-93a313326
- 🐙 GitHub: github.com/Revathi-185

---

## 📄 License

This project uses publicly available data from Kaggle under the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) license.

