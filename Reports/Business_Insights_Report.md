# 📊 Business Insights & Recommendations Report
## Olist Brazilian E-Commerce Retail Analytics Project

---

## 1. Executive Summary

This report summarizes key findings from an end-to-end analysis of **Olist Brazilian E-Commerce** marketplace data (**2016–2018**) across **Microsoft Excel**, **Python**, **SQL Server**, and **Power BI**.

### Headline KPIs (All Orders vs. Delivered Orders)

| Metric | All Orders (Power BI / Raw) | Delivered Orders (SQL / Python Cleaned) |
|---|---|---|
| **Total Revenue** | R$ 15,843,553.24 (`15.84M`) | R$ 15,415,798.00 *(Python cleaned)* / R$ 15,419,773.75 *(SQL delivered)* |
| **Total Orders** | 99,441 | 96,478 delivered *(96,455 with valid positive delivery days)* |
| **Unique Customers** | 96,096 | 93,335 |
| **Average Order Value (AOV)** | R$ 159.33 | R$ 159.82 |
| **Delivery Success Rate** | 97.02% (96,478 / 99,441) | 100% of filtered subset |
| **Average Review Score** | 4.09 / 5.0 (99,224 reviews) | 4.08 / 5.0 |
| **Average Delivery Time** | 12.50 days *(calendar diff)* | 12.0 days *(Python `dt.days`)* |

> **Why are All Orders vs. Delivered numbers slightly different?**  
> All-orders metrics include non-delivered statuses (`shipped`: 1,107, `canceled`: 625, `unavailable`: 609, `invoiced`: 314, `processing`: 301, `created`: 5, `approved`: 2). Revenue reporting in SQL/Python isolates `delivered` orders for realized revenue accuracy, while Power BI shows full-funnel totals and status splits interactively.

---

## 2. Revenue & Sales Growth Trends

1. **Rapid Scale-Up & Black Friday Surge (Nov 2017):**
   - Marketplace revenue grew from **R$ 46,490.66** in **Oct 2016** and **R$ 127,482.37** in **Jan 2017** to an all-time monthly peak of **R$ 1,153,120.86** in **November 2017** (a **+53.5%** jump over Oct 2017's **R$ 751,117.01**, driven by Black Friday promotions).
   - Momentum stayed strong throughout **2018**, maintaining **R$ 965K–R$ 1.13M/month** from Jan to Aug 2018 (peaking in **April 2018** at **R$ 1,132,878.93**).
   - *(Note: Sept 2018 drops sharply in raw charts because the dataset ends mid-cycle with only partial records.)*

2. **Top Product Categories (Delivered Orders):**
   | Rank | Category (English) | Delivered Revenue (R$) | Total Orders | Avg Item Price (R$) |
   |---|---|---|---|---|
   | 1 | `health_beauty` | R$ 1,412,089.53 | 8,647 | R$ 130.28 |
   | 2 | `watches_gifts` | R$ 1,263,879.82 | 5,492 | R$ 199.07 |
   | 3 | `bed_bath_table` | R$ 1,224,248.94 | 9,270 | R$ 93.43 |
   | 4 | `sports_leisure` | R$ 1,118,062.91 | 7,529 | R$ 113.25 |
   | 5 | `computers_accessories` | R$ 1,032,362.68 | 6,526 | R$ 116.28 |

   - **Key Insight:** **`bed_bath_table`** generates the **highest order volume** (9,270 delivered orders), while **`health_beauty`** generates the **highest revenue** (R$ 1.41M), and **`watches_gifts`** ranks #2 in revenue despite #7 in order count because of its high average item price (**R$ 199.07**).

3. **Payment Preferences (103,886 Transactions, R$ 16,008,872.12 Total Value):**
   - **Credit Card:** 76,795 transactions — **R$ 12,542,084.19 (78.34%)**
   - **Boleto (Brazilian cash voucher):** 19,784 transactions — **R$ 2,869,361.27 (17.92%)**
   - **Voucher:** 5,775 transactions — **R$ 379,436.87 (2.37%)**
   - **Debit Card:** 1,529 transactions — **R$ 217,989.79 (1.36%)**

---

## 3. Customer & Geographic Insights

1. **Heavy Concentration in Southeast Brazil (`SP`, `RJ`, `MG`):**
   - **São Paulo (`SP`):** **R$ 5,767,450.37** revenue across **40,483** delivered orders (**39,138** unique customers) — alone accounting for **~37.4%** of delivered revenue!
   - **Rio de Janeiro (`RJ`):** **R$ 2,054,884.12** (12,348 orders)
   - **Minas Gerais (`MG`):** **R$ 1,818,891.67** (11,354 orders)
   - Together, the **top 3 states (`SP`, `RJ`, `MG`)** generate **R$ 9.64M (~62.5%)** of total delivered marketplace revenue.

2. **Extremely Low Repeat Customer Rate (3.12%):**
   - Out of **96,096 unique customers** (`customer_unique_id`), only **2,997 (3.12%)** placed more than one order; **96.88%** are one-time buyers.
   - Improving retention represents one of Olist's largest untapped revenue levers.

3. **Bimodal Review Distribution (Avg Score: 4.09 / 5.0):**
   - **5 Stars:** 57,328 (**57.78%**)
   - **4 Stars:** 19,142 (**19.29%**)
   - **3 Stars:** 8,179 (**8.24%**)
   - **2 Stars:** 3,151 (**3.18%**)
   - **1 Star:** 11,424 (**11.51%**)
   - While **77.07%** of reviews are 4 or 5 stars, there is a notable **1-star spike (11.51%)**, heavily linked to late deliveries.

---

## 4. Logistics & Delivery Performance

1. **On-Time vs. Delayed Split:**
   - **On-Time Delivered:** **88,652 orders** (**89.14%** of all 99,441 orders; **91.89%** of delivered orders)
   - **Delayed Delivered:** **7,826 orders** (**7.87%** of all orders; **8.11%** of delivered orders)
   - **Not Delivered (In-transit / Canceled / Unavailable):** **2,963 orders** (**2.98%**)

2. **Late Delivery Destroys Customer Ratings (-1.73 Stars!):**
   - **On-Time Orders:** Average review score = **4.29 / 5.0** ⭐
   - **Delayed Orders:** Average review score = **2.57 / 5.0** ⚠️
   - Delivery timeliness is the single strongest operational driver of 1-star reviews.

3. **Regional Delivery Gap (North vs. Southeast):**
   - **Fastest States (Avg Delivery Days):** `SP` (**8.3 days**), `PR` (**11.5 days**), `MG` (**11.5 days**), `DF` (**12.5 days**), `SC` (**14.5 days**).
   - **Slowest States (Avg Delivery Days):** `RR` (**29.0 days**), `AP` (**26.7 days**), `AM` (**26.0 days**), `AL` (**24.0 days**), `PA` (**23.3 days**).
   - Remote North/Northeast customers wait **3× longer** than São Paulo customers.

---

## 5. Actionable Business Recommendations

1. **Launch a Post-Purchase Loyalty & Retention Program:**
   - **Finding:** Only **3.12%** of customers buy a second time.
   - **Action:** Trigger automated 30-day follow-up coupons on high-frequency categories (`bed_bath_table`, `health_beauty`, `pet_shop`) and bundle complementary products at checkout.
   - **Expected Impact:** Lifting repeat purchases from **3.1% → 6%** could add **~R$ 450K+ in incremental revenue** without extra customer acquisition spend.

2. **Target Delayed Logistics Corridors & Proactive ETA Alerts:**
   - **Finding:** Delayed orders average **2.57 stars** vs. **4.29 stars** for on-time orders, and North states (`RR`, `AP`, `AM`) take **26–29 days**.
   - **Action:** Set realistic SLA buffers for North/Northeast carriers, partner with regional fulfillment hubs outside `SP`, and send proactive SMS/email delay notifications + small apology vouchers before customers leave a 1-star review.

3. **Replicate November Black Friday Playbook in Q2/Q3:**
   - **Finding:** **Nov 2017** spiked **+53.5%** MoM to **R$ 1.15M**.
   - **Action:** Run mid-year flash campaigns (e.g., Brazil Mother's Day in May, Father's Day in August) featuring top-revenue categories (`health_beauty`, `watches_gifts`) and credit-card installment promotions (since **78.34%** of revenue comes via credit cards).

4. **Reduce 1-2% Unavailable/Canceled Order Leakage:**
   - **Finding:** **1,234 orders** were either `canceled` (625) or `unavailable` (609).
   - **Action:** Implement real-time seller inventory sync before checkout confirmation and penalize sellers with repeated stockout cancellations.

---

*Prepared using verified outputs from `Excel/Olist_Excel_Analysis.xlsx`, `Python/scripts/step4_data_cleaning_eda.py`, `SQL/scripts/step5c_business_queries.sql`, and `PowerBI/Retail_Dashboard.pbix`.*
