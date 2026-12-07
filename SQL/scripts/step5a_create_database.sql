-- ============================================================
-- STEP 5A: CREATE DATABASE AND TABLES
-- Project: Retail Sales & Customer Insights (Olist Dataset)
-- ============================================================
-- 
-- WHAT IS SQL? Simple ga cheppali ante:
-- SQL = Structured Query Language
-- Database lo data store cheyyadaniki, retrieve cheyyadaniki
-- SQL use chestam. Excel lanti table, kani powerful!
-- ============================================================

-- ── STEP 1: Create Database ──────────────────────────────────
-- "CREATE DATABASE" means: new database create cheyyi
-- IG: New folder create chestunam, anni tables ikkadey untayi

USE master;
GO

IF EXISTS (SELECT name FROM sys.databases WHERE name = 'OlistRetailDB')
    DROP DATABASE OlistRetailDB;
GO

CREATE DATABASE OlistRetailDB;
GO

-- Now switch to our new database
USE OlistRetailDB;
GO

PRINT '✅ Database OlistRetailDB created successfully!';
GO

-- ── STEP 2: Create Tables ────────────────────────────────────
-- Each table = one CSV file
-- Primary Keys = unique identifier for each row
-- Foreign Keys = link between tables (like VLOOKUP in Excel)

-- ─────────────────────────────────────────────
-- TABLE 1: CUSTOMERS
-- ─────────────────────────────────────────────
CREATE TABLE customers (
    customer_id             VARCHAR(50)  PRIMARY KEY,  -- Unique per order
    customer_unique_id      VARCHAR(50)  NOT NULL,     -- True unique customer
    customer_zip_code_prefix INT,
    customer_city           VARCHAR(100),
    customer_state          CHAR(2)                    -- SP, RJ, MG etc.
);
GO
PRINT '✅ Table: customers created';

-- ─────────────────────────────────────────────
-- TABLE 2: ORDERS
-- ─────────────────────────────────────────────
CREATE TABLE orders (
    order_id                        VARCHAR(50)  PRIMARY KEY,
    customer_id                     VARCHAR(50)  REFERENCES customers(customer_id),
    order_status                    VARCHAR(20),
    order_purchase_timestamp        DATETIME,
    order_approved_at               DATETIME,
    order_delivered_carrier_date    DATETIME,
    order_delivered_customer_date   DATETIME,
    order_estimated_delivery_date   DATETIME
);
GO
PRINT '✅ Table: orders created';

-- ─────────────────────────────────────────────
-- TABLE 3: PRODUCTS
-- ─────────────────────────────────────────────
CREATE TABLE products (
    product_id                  VARCHAR(50)  PRIMARY KEY,
    product_category_name       VARCHAR(100),
    product_name_lenght         INT,
    product_description_lenght  INT,
    product_photos_qty          INT,
    product_weight_g            FLOAT,
    product_length_cm           FLOAT,
    product_height_cm           FLOAT,
    product_width_cm            FLOAT
);
GO
PRINT '✅ Table: products created';

-- ─────────────────────────────────────────────
-- TABLE 4: SELLERS
-- ─────────────────────────────────────────────
CREATE TABLE sellers (
    seller_id               VARCHAR(50)  PRIMARY KEY,
    seller_zip_code_prefix  INT,
    seller_city             VARCHAR(100),
    seller_state            CHAR(2)
);
GO
PRINT '✅ Table: sellers created';

-- ─────────────────────────────────────────────
-- TABLE 5: ORDER ITEMS
-- ─────────────────────────────────────────────
CREATE TABLE order_items (
    order_id            VARCHAR(50)  REFERENCES orders(order_id),
    order_item_id       INT,
    product_id          VARCHAR(50)  REFERENCES products(product_id),
    seller_id           VARCHAR(50)  REFERENCES sellers(seller_id),
    shipping_limit_date DATETIME,
    price               DECIMAL(10,2),
    freight_value       DECIMAL(10,2),
    PRIMARY KEY (order_id, order_item_id)   -- Composite Primary Key
);
GO
PRINT '✅ Table: order_items created';

-- ─────────────────────────────────────────────
-- TABLE 6: PAYMENTS
-- ─────────────────────────────────────────────
CREATE TABLE payments (
    order_id                VARCHAR(50)  REFERENCES orders(order_id),
    payment_sequential      INT,
    payment_type            VARCHAR(20),
    payment_installments    INT,
    payment_value           DECIMAL(10,2),
    PRIMARY KEY (order_id, payment_sequential)
);
GO
PRINT '✅ Table: payments created';

-- ─────────────────────────────────────────────
-- TABLE 7: REVIEWS
-- ─────────────────────────────────────────────
CREATE TABLE reviews (
    review_id               VARCHAR(50),
    order_id                VARCHAR(50)  REFERENCES orders(order_id),
    review_score            INT          CHECK (review_score BETWEEN 1 AND 5),
    review_comment_title    VARCHAR(100),
    review_comment_message  VARCHAR(MAX),
    review_creation_date    DATETIME,
    review_answer_timestamp DATETIME
);
GO
PRINT '✅ Table: reviews created';

-- ─────────────────────────────────────────────
-- TABLE 8: CATEGORY TRANSLATION
-- ─────────────────────────────────────────────
CREATE TABLE category_translation (
    product_category_name           VARCHAR(100)  PRIMARY KEY,
    product_category_name_english   VARCHAR(100)
);
GO
PRINT '✅ Table: category_translation created';

-- ─────────────────────────────────────────────
-- VERIFY ALL TABLES CREATED
-- ─────────────────────────────────────────────
SELECT 
    TABLE_NAME,
    TABLE_TYPE
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME;
GO

PRINT '';
PRINT '✅ ALL TABLES CREATED SUCCESSFULLY!';
PRINT 'Next: Run step5b_import_data.sql to load CSV data';
GO

