# 📊 STEP 2: Dataset Exploration Report
## Olist Brazilian E-Commerce Dataset

> [!IMPORTANT]
> All data sourced from actual CSV files. No values invented. Original files are **NOT modified**.

---

## 📁 Master Summary — All 9 Datasets

| # | Dataset Name | File | Rows | Columns | Size |
|---|---|---|---|---|---|
| 1 | Orders | olist_orders_dataset.csv | **99,441** | 8 | 16.84 MB |
| 2 | Order Items | olist_order_items_dataset.csv | **112,650** | 7 | 14.72 MB |
| 3 | Customers | olist_customers_dataset.csv | **99,441** | 5 | 8.62 MB |
| 4 | Products | olist_products_dataset.csv | **32,951** | 9 | 2.27 MB |
| 5 | Sellers | olist_sellers_dataset.csv | **3,095** | 4 | 0.17 MB |
| 6 | Payments | olist_order_payments_dataset.csv | **103,886** | 5 | 5.51 MB |
| 7 | Reviews | olist_order_reviews_dataset.csv | **104,719** | 7 | 13.78 MB |
| 8 | Geolocation | olist_geolocation_dataset.csv | **1,000,163** | 5 | 58.44 MB |
| 9 | Category Translation | product_category_name_translation.csv | **71** | 2 | < 1 MB |

**Total records across all files: ~1,556,421**

---

## 📂 Detailed Dataset Breakdown

---

### 1️⃣ Orders Dataset
**File:** `olist_orders_dataset.csv` | **99,441 rows × 8 columns**

> This is the CORE table — every single purchase made on Olist is here. Think of it as the main "bill" table.

| Column | Data Type | Description |
|--------|-----------|-------------|
| `order_id` | Text (UUID) | 🔑 **Primary Key** — Unique ID for each order |
| `customer_id` | Text (UUID) | 🔗 Foreign Key → Customers table |
| `order_status` | Text | Current status: delivered, shipped, cancelled, etc. |
| `order_purchase_timestamp` | DateTime | When customer placed the order |
| `order_approved_at` | DateTime | When payment was approved |
| `order_delivered_carrier_date` | DateTime | When handed to delivery carrier |
| `order_delivered_customer_date` | DateTime | When customer actually received it |
| `order_estimated_delivery_date` | DateTime | Estimated delivery date promised |

**Sample Row:**
```
order_id: e481f51cbdc54678b7cc49136f2d6af7
status: delivered
purchase: 2017-10-02 10:56:33
delivered: 2017-10-10 21:25:13
estimated: 2017-10-18 00:00:00
```

**⚠️ Known Missing Values:** `order_approved_at`, `order_delivered_carrier_date`, `order_delivered_customer_date` — these are NULL for cancelled/unavailable orders.

---

### 2️⃣ Order Items Dataset
**File:** `olist_order_items_dataset.csv` | **112,650 rows × 7 columns**

> One order can have multiple items. This table has one row PER ITEM. That's why it has MORE rows than orders (112K vs 99K).

| Column | Data Type | Description |
|--------|-----------|-------------|
| `order_id` | Text (UUID) | 🔗 Foreign Key → Orders table |
| `order_item_id` | Integer | Item sequence number within the order (1, 2, 3...) |
| `product_id` | Text (UUID) | 🔗 Foreign Key → Products table |
| `seller_id` | Text (UUID) | 🔗 Foreign Key → Sellers table |
| `shipping_limit_date` | DateTime | Deadline for seller to ship |
| `price` | Decimal | Product price in Brazilian Reais (R\$) |
| `freight_value` | Decimal | Shipping cost in R\$ |

**🔑 Composite Primary Key:** `order_id` + `order_item_id` together make each row unique.

**Sample Row:**
```
order_id: 00010242fe8c5a6d1ba2dd792cb16214
item_id: 1
price: R$ 58.90
freight: R$ 13.29
```

---

### 3️⃣ Customers Dataset
**File:** `olist_customers_dataset.csv` | **99,441 rows × 5 columns**

> Contains customer location information. Note: same person can appear multiple times with different `customer_id` (one per order), but same `customer_unique_id`.

| Column | Data Type | Description |
|--------|-----------|-------------|
| `customer_id` | Text (UUID) | 🔑 **Primary Key** — Unique per ORDER |
| `customer_unique_id` | Text (UUID) | True unique customer identifier (for repeat buyers) |
| `customer_zip_code_prefix` | Integer | First 5 digits of ZIP code |
| `customer_city` | Text | Customer's city |
| `customer_state` | Text | Brazilian state abbreviation (SP, RJ, MG...) |

> [!NOTE]
> **Teluglish:** `customer_id` ప్రతి order కి different గా ఉంటుంది. But same person repeatedly buy చేస్తే, `customer_unique_id` same గా ఉంటుంది. Repeat customers ని identify చేయడానికి `customer_unique_id` వాడాలి.

---

### 4️⃣ Products Dataset
**File:** `olist_products_dataset.csv` | **32,951 rows × 9 columns**

> The product catalog — what items were sold, their categories, and physical dimensions.

| Column | Data Type | Description |
|--------|-----------|-------------|
| `product_id` | Text (UUID) | 🔑 **Primary Key** |
| `product_category_name` | Text | Category in Portuguese (e.g., `cama_mesa_banho`) |
| `product_name_lenght` | Integer | Number of characters in product name |
| `product_description_lenght` | Integer | Description character count |
| `product_photos_qty` | Integer | Number of product photos |
| `product_weight_g` | Integer | Weight in grams |
| `product_length_cm` | Integer | Length in centimeters |
| `product_height_cm` | Integer | Height in centimeters |
| `product_width_cm` | Integer | Width in centimeters |

**⚠️ Known Missing Values:** `product_category_name`, `product_name_lenght`, `product_description_lenght`, `product_photos_qty`, `product_weight_g`, dimensions — some products have incomplete info.

> [!NOTE]
> `product_name_lenght` is a spelling mistake in the original dataset — it should be `product_name_length`. We keep it as-is.

---

### 5️⃣ Sellers Dataset
**File:** `olist_sellers_dataset.csv` | **3,095 rows × 4 columns**

> Information about sellers (merchants) who list products on Olist.

| Column | Data Type | Description |
|--------|-----------|-------------|
| `seller_id` | Text (UUID) | 🔑 **Primary Key** |
| `seller_zip_code_prefix` | Integer | Seller's ZIP code (first 5 digits) |
| `seller_city` | Text | Seller's city |
| `seller_state` | Text | Seller's state abbreviation |

✅ This is the smallest table — only 3,095 sellers serve all 99,441 orders!

---

### 6️⃣ Payments Dataset
**File:** `olist_order_payments_dataset.csv` | **103,886 rows × 5 columns**

> How customers paid for their orders. One order can have multiple payment methods (e.g., credit card + voucher).

| Column | Data Type | Description |
|--------|-----------|-------------|
| `order_id` | Text (UUID) | 🔗 Foreign Key → Orders table |
| `payment_sequential` | Integer | Payment sequence (1, 2... if multiple methods) |
| `payment_type` | Text | Method: credit_card, boleto, voucher, debit_card |
| `payment_installments` | Integer | Number of installments (Brazil loves installments!) |
| `payment_value` | Decimal | Amount paid in this transaction (R\$) |

**Sample Row:**
```
order_id: b81ef226f3fe1789b1e8b2acac839d17
payment_type: credit_card
installments: 8
value: R$ 99.33
```

> [!NOTE]
> **Teluglish:** Brazil లో credit card ద్వారా `installments` లో pay చేయడం చాలా common. ఒకే R\$500 product ని 10 installments లో pay చేయవచ్చు — monthly R\$50 గా.

---

### 7️⃣ Reviews Dataset
**File:** `olist_order_reviews_dataset.csv` | **104,719 rows × 7 columns**

> Customer feedback and ratings after delivery.

| Column | Data Type | Description |
|--------|-----------|-------------|
| `review_id` | Text (UUID) | 🔑 **Primary Key** |
| `order_id` | Text (UUID) | 🔗 Foreign Key → Orders table |
| `review_score` | Integer | Rating: 1 (worst) to 5 (best) ⭐ |
| `review_comment_title` | Text | Short review title (often empty) |
| `review_comment_message` | Text | Full review text (often empty) |
| `review_creation_date` | DateTime | When customer was asked to review |
| `review_answer_timestamp` | DateTime | When customer submitted the review |

**⚠️ Known Missing Values:** `review_comment_title` and `review_comment_message` — most customers only give a star rating without writing a comment.

**Sample Row:**
```
review_id: 7bc2406110b926393aa56f80a40eba40
order_id: 73fc7af87114b39712e6da79b0a377eb
score: 4 ⭐⭐⭐⭐
comment: (empty)
```

---

### 8️⃣ Geolocation Dataset
**File:** `olist_geolocation_dataset.csv` | **1,000,163 rows × 5 columns**

> Maps Brazilian ZIP codes to latitude/longitude coordinates — used for map visualizations.

| Column | Data Type | Description |
|--------|-----------|-------------|
| `geolocation_zip_code_prefix` | Integer | ZIP code (first 5 digits) |
| `geolocation_lat` | Decimal | Latitude coordinate |
| `geolocation_lng` | Decimal | Longitude coordinate |
| `geolocation_city` | Text | City name |
| `geolocation_state` | Text | State abbreviation |

**⚠️ Note:** 1 million rows because each ZIP can have many lat/lng coordinate points. For analysis, we'll use average lat/lng per ZIP.

---

### 9️⃣ Category Translation Dataset
**File:** `product_category_name_translation.csv` | **71 rows × 2 columns**

> Translates Portuguese category names to English — essential for readable reports!

| Column | Data Type | Description |
|--------|-----------|-------------|
| `product_category_name` | Text | 🔑 Primary Key — Portuguese category name |
| `product_category_name_english` | Text | English translation |

**Examples:**
```
cama_mesa_banho     → bed_bath_table
esporte_lazer       → sports_leisure
informatica_acessorios → computers_accessories
beleza_saude        → health_beauty
```

---

## 🔗 Dataset Relationship Map (Entity Relationship)

```mermaid
erDiagram
    CUSTOMERS {
        string customer_id PK
        string customer_unique_id
        int customer_zip_code_prefix
        string customer_city
        string customer_state
    }
    ORDERS {
        string order_id PK
        string customer_id FK
        string order_status
        datetime order_purchase_timestamp
        datetime order_approved_at
        datetime order_delivered_customer_date
        datetime order_estimated_delivery_date
    }
    ORDER_ITEMS {
        string order_id FK
        int order_item_id
        string product_id FK
        string seller_id FK
        decimal price
        decimal freight_value
    }
    PRODUCTS {
        string product_id PK
        string product_category_name FK
        int product_weight_g
    }
    SELLERS {
        string seller_id PK
        int seller_zip_code_prefix
        string seller_city
        string seller_state
    }
    PAYMENTS {
        string order_id FK
        int payment_sequential
        string payment_type
        decimal payment_value
    }
    REVIEWS {
        string review_id PK
        string order_id FK
        int review_score
    }
    CATEGORY_TRANSLATION {
        string product_category_name PK
        string product_category_name_english
    }
    GEOLOCATION {
        int geolocation_zip_code_prefix PK
        decimal geolocation_lat
        decimal geolocation_lng
        string geolocation_city
        string geolocation_state
    }

    CUSTOMERS ||--o{ ORDERS : "places"
    ORDERS ||--|{ ORDER_ITEMS : "contains"
    ORDER_ITEMS }|--|| PRODUCTS : "references"
    ORDER_ITEMS }|--|| SELLERS : "sold by"
    ORDERS ||--|{ PAYMENTS : "paid via"
    ORDERS ||--o{ REVIEWS : "reviewed in"
    PRODUCTS }|--o| CATEGORY_TRANSLATION : "translated by"
    CUSTOMERS }|--o| GEOLOCATION : "located at"
    SELLERS }|--o| GEOLOCATION : "located at"
```

---

## ⚠️ Missing Values Summary

| Dataset | Columns with Missing Values | Impact |
|---------|----------------------------|--------|
| Orders | `order_approved_at`, `order_delivered_carrier_date`, `order_delivered_customer_date` | Normal — cancelled orders won't have these dates |
| Products | `product_category_name`, weight & dimensions | Need to handle in Python cleaning |
| Reviews | `review_comment_title`, `review_comment_message` | Expected — most users don't write text reviews |
| Others | None significant | ✅ Clean |

---

## 🔑 Primary Key Summary

| Dataset | Primary Key | Unique? |
|---------|-------------|---------|
| Orders | `order_id` | ✅ Yes — 99,441 unique orders |
| Order Items | `order_id` + `order_item_id` | ✅ Composite PK |
| Customers | `customer_id` | ✅ Yes — 1 per order |
| Products | `product_id` | ✅ Yes |
| Sellers | `seller_id` | ✅ Yes |
| Payments | `order_id` + `payment_sequential` | ✅ Composite PK |
| Reviews | `review_id` | ✅ Yes |
| Geolocation | `zip_code_prefix` | ⚠️ NOT unique (multiple coordinates per ZIP) |
| Category Translation | `product_category_name` | ✅ Yes |

---

## 🌟 Key Observations

1. **99,441 orders** placed over ~2 years (2016–2018)
2. **112,650 order items** → average ~1.13 items per order
3. **3,095 sellers** serving nearly 100K customers
4. **32,951 unique products** across 71 categories
5. **Geolocation** has 1 million rows — largest file, needs aggregation
6. **Reviews** have 104,719 entries — more than orders because some orders get reviewed multiple times
7. **Category names are in Portuguese** — need translation table join
8. **Payment installments** are common — Brazil's consumer credit culture
9. **Date range:** 2016 to 2018 (confirmed by sample data)
10. **Missing delivery dates** in Orders are expected for non-delivered orders

---

## ✅ Step 2 Status: COMPLETE

**Next Step → STEP 3: Excel Data Exploration**
- Open the CSV files in Excel
- Create Pivot Tables
- Calculate initial KPIs with formulas
