-- ============================================================
-- STEP 5B: IMPORT CSV DATA INTO SQL SERVER TABLES
-- ============================================================
-- BULK INSERT = CSV file nundi SQL table lo data load cheyyadam
-- Excel lo "Import" chestunam, kani SQL lo automatically!
-- ============================================================

USE OlistRetailDB;
GO

-- ─────────────────────────────────────────────
-- IMPORT 1: CUSTOMERS
-- ─────────────────────────────────────────────
PRINT 'Loading customers...';
BULK INSERT customers
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_customers_dataset.csv'
WITH (
    FIRSTROW = 2,           -- Skip header row (row 1)
    FIELDTERMINATOR = ',',  -- Columns separated by comma
    ROWTERMINATOR = '\n',   -- Rows separated by newline
    TABLOCK,
    CODEPAGE = '65001'      -- UTF-8 encoding
);
PRINT '✅ Customers loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 2: ORDERS
-- ─────────────────────────────────────────────
PRINT 'Loading orders...';
BULK INSERT orders
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_orders_dataset.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Orders loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 3: PRODUCTS
-- ─────────────────────────────────────────────
PRINT 'Loading products...';
BULK INSERT products
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_products_dataset.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Products loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 4: SELLERS
-- ─────────────────────────────────────────────
PRINT 'Loading sellers...';
BULK INSERT sellers
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_sellers_dataset.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Sellers loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 5: ORDER ITEMS
-- ─────────────────────────────────────────────
PRINT 'Loading order items...';
BULK INSERT order_items
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_order_items_dataset.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Order items loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 6: PAYMENTS
-- ─────────────────────────────────────────────
PRINT 'Loading payments...';
BULK INSERT payments
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_order_payments_dataset.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Payments loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 7: REVIEWS
-- ─────────────────────────────────────────────
PRINT 'Loading reviews...';
BULK INSERT reviews
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\olist_order_reviews_dataset.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Reviews loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- IMPORT 8: CATEGORY TRANSLATION
-- ─────────────────────────────────────────────
PRINT 'Loading category translation...';
BULK INSERT category_translation
FROM 'C:\Users\Lenovo\Desktop\Retail_Analytics_Project\Dataset\Raw\product_category_name_translation.csv'
WITH (
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK,
    CODEPAGE = '65001'
);
PRINT '✅ Category translation loaded: ' + CAST(@@ROWCOUNT AS VARCHAR) + ' rows';
GO

-- ─────────────────────────────────────────────
-- VERIFY DATA LOADED CORRECTLY
-- ─────────────────────────────────────────────
PRINT '';
PRINT '=== DATA LOAD VERIFICATION ===';
SELECT 'customers'           AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL
SELECT 'orders',              COUNT(*) FROM orders
UNION ALL
SELECT 'products',            COUNT(*) FROM products
UNION ALL
SELECT 'sellers',             COUNT(*) FROM sellers
UNION ALL
SELECT 'order_items',         COUNT(*) FROM order_items
UNION ALL
SELECT 'payments',            COUNT(*) FROM payments
UNION ALL
SELECT 'reviews',             COUNT(*) FROM reviews
UNION ALL
SELECT 'category_translation',COUNT(*) FROM category_translation;
GO

PRINT '✅ ALL DATA IMPORTED SUCCESSFULLY!';
PRINT 'Next: Run step5c_business_queries.sql';
GO

