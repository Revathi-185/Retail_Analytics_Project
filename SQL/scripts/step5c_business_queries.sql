-- ============================================================
-- STEP 5C: BUSINESS ANALYSIS QUERIES
-- Project: Retail Sales & Customer Insights (Olist Dataset)
-- ============================================================
-- 10 Business Questions answered using SQL!
-- ============================================================

USE OlistRetailDB;
GO

-- ============================================================
-- Q1: What is the TOTAL REVENUE?
-- ============================================================
-- SUM() = anni values add cheyyi
-- price + freight_value = product cost + shipping cost = total revenue

SELECT 
    'Total Revenue' AS metric,
    CONCAT('R$ ', FORMAT(SUM(price + freight_value), 'N2')) AS value
FROM order_items oi
INNER JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered';
GO

-- ============================================================
-- Q2: What is the TOTAL NUMBER OF ORDERS?
-- ============================================================
-- COUNT(DISTINCT) = unique orders count cheyyi
-- (order_items lo same order_id multiple rows untundi)

SELECT 
    'Total Orders'          AS metric, FORMAT(COUNT(DISTINCT order_id), 'N0') AS value FROM orders
UNION ALL
SELECT 'Delivered Orders',  FORMAT(COUNT(DISTINCT order_id), 'N0') FROM orders WHERE order_status = 'delivered'
UNION ALL
SELECT 'Cancelled Orders',  FORMAT(COUNT(DISTINCT order_id), 'N0') FROM orders WHERE order_status = 'canceled'
UNION ALL
SELECT 'Delivery Rate %',   FORMAT(
    100.0 * SUM(CASE WHEN order_status = 'delivered' THEN 1 ELSE 0 END) / COUNT(*), 'N2')
FROM orders;
GO

-- ============================================================
-- Q3: What is the AVERAGE ORDER VALUE?
-- ============================================================
-- CTE (Common Table Expression) = temporary result set
-- WITH keyword se start avutundi
-- subquery ki naam pettukodam laga

WITH order_totals AS (
    SELECT 
        oi.order_id,
        SUM(oi.price + oi.freight_value) AS order_total
    FROM order_items oi
    INNER JOIN orders o ON oi.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY oi.order_id
)
SELECT 
    'Average Order Value'   AS metric,
    CONCAT('R$ ', FORMAT(AVG(order_total), 'N2')) AS value,
    CONCAT('R$ ', FORMAT(MIN(order_total), 'N2')) AS min_order,
    CONCAT('R$ ', FORMAT(MAX(order_total), 'N2')) AS max_order
FROM order_totals;
GO

-- ============================================================
-- Q4: Which PRODUCTS generate highest REVENUE?
-- ============================================================
-- TOP 10 = first 10 rows matrame show cheyyi
-- ORDER BY DESC = highest to lowest sort cheyyi
-- JOIN = two tables link cheyyi

SELECT TOP 10
    p.product_id,
    ct.product_category_name_english    AS category,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS total_revenue,
    COUNT(DISTINCT oi.order_id)         AS times_ordered,
    ROUND(AVG(oi.price), 2)             AS avg_price
FROM order_items oi
INNER JOIN orders o   ON oi.order_id  = o.order_id
INNER JOIN products p ON oi.product_id = p.product_id
LEFT JOIN  category_translation ct ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY p.product_id, ct.product_category_name_english
ORDER BY total_revenue DESC;
GO

-- ============================================================
-- Q5: Which PRODUCT CATEGORIES perform best?
-- ============================================================
-- GROUP BY = same category ni group cheyyi
-- RANK() = window function - ranking ivvali

WITH category_revenue AS (
    SELECT 
        COALESCE(ct.product_category_name_english, 'other') AS category,
        ROUND(SUM(oi.price + oi.freight_value), 2)          AS total_revenue,
        COUNT(DISTINCT oi.order_id)                          AS total_orders,
        ROUND(AVG(oi.price), 2)                             AS avg_price
    FROM order_items oi
    INNER JOIN orders o   ON oi.order_id   = o.order_id
    INNER JOIN products p ON oi.product_id = p.product_id
    LEFT JOIN  category_translation ct ON p.product_category_name = ct.product_category_name
    WHERE o.order_status = 'delivered'
    GROUP BY COALESCE(ct.product_category_name_english, 'other')
)
SELECT TOP 15
    RANK() OVER (ORDER BY total_revenue DESC) AS rank,
    category,
    FORMAT(total_revenue, 'N2')  AS total_revenue_R$,
    FORMAT(total_orders, 'N0')   AS total_orders,
    FORMAT(avg_price, 'N2')      AS avg_price_R$
FROM category_revenue
ORDER BY total_revenue DESC;
GO

-- ============================================================
-- Q6: Which STATES generate highest sales?
-- ============================================================
-- LEFT JOIN = customer table lo state information teesukuntam
-- even if some orders don't have customer data

SELECT TOP 10
    c.customer_state                                AS state,
    COUNT(DISTINCT o.order_id)                      AS total_orders,
    FORMAT(SUM(oi.price + oi.freight_value), 'N2') AS total_revenue_R$,
    FORMAT(AVG(oi.price), 'N2')                    AS avg_order_price_R$,
    COUNT(DISTINCT c.customer_unique_id)            AS unique_customers
FROM orders o
INNER JOIN customers c  ON o.customer_id  = c.customer_id
INNER JOIN order_items oi ON o.order_id   = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY SUM(oi.price + oi.freight_value) DESC;
GO

-- ============================================================
-- Q7: Who are the TOP CUSTOMERS?
-- ============================================================
-- customer_unique_id = real customer identity
-- (same person multiple orders chestunte different customer_id untundi)

SELECT TOP 10
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    COUNT(DISTINCT o.order_id)                      AS total_orders,
    FORMAT(SUM(oi.price + oi.freight_value), 'N2') AS total_spent_R$,
    FORMAT(AVG(r.review_score), 'N1')              AS avg_review_given
FROM orders o
INNER JOIN customers c    ON o.customer_id  = c.customer_id
INNER JOIN order_items oi ON o.order_id     = oi.order_id
LEFT JOIN  reviews r      ON o.order_id     = r.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id, c.customer_city, c.customer_state
HAVING COUNT(DISTINCT o.order_id) > 1   -- Only repeat customers
ORDER BY total_orders DESC, SUM(oi.price + oi.freight_value) DESC;
GO

-- ============================================================
-- Q8: What are the MONTHLY SALES TRENDS?
-- ============================================================
-- DATEPART() = date nundi year/month extract cheyyi
-- LAG() = window function - previous row value teesukuntam (MoM growth)

WITH monthly_sales AS (
    SELECT
        DATEPART(YEAR,  o.order_purchase_timestamp) AS yr,
        DATEPART(MONTH, o.order_purchase_timestamp) AS mn,
        FORMAT(o.order_purchase_timestamp, 'yyyy-MM') AS month_year,
        COUNT(DISTINCT o.order_id)                  AS total_orders,
        ROUND(SUM(oi.price + oi.freight_value), 2) AS monthly_revenue
    FROM orders o
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_purchase_timestamp IS NOT NULL
    GROUP BY 
        DATEPART(YEAR,  o.order_purchase_timestamp),
        DATEPART(MONTH, o.order_purchase_timestamp),
        FORMAT(o.order_purchase_timestamp, 'yyyy-MM')
)
SELECT 
    month_year,
    FORMAT(total_orders, 'N0')      AS total_orders,
    FORMAT(monthly_revenue, 'N2')   AS revenue_R$,
    FORMAT(monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY yr, mn), 'N2') AS mom_change_R$,
    FORMAT(100.0 * (monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY yr, mn))
        / NULLIF(LAG(monthly_revenue) OVER (ORDER BY yr, mn), 0), 'N1') + '%' AS mom_growth
FROM monthly_sales
ORDER BY yr, mn;
GO

-- ============================================================
-- Q9: What is the ORDER CANCELLATION RATE?
-- ============================================================
-- CASE WHEN = IF/ELSE logic (Excel lo IF formula lanti)

SELECT 
    order_status,
    COUNT(*)                                        AS order_count,
    FORMAT(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 'N2') + '%' AS percentage
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;
GO

-- ============================================================
-- Q10: How long does DELIVERY take on average?
-- ============================================================
-- DATEDIFF() = two dates madhya difference calculate cheyyi
-- CASE WHEN = on-time vs delayed classify cheyyi

SELECT
    FORMAT(AVG(DATEDIFF(DAY, 
        order_purchase_timestamp, 
        order_delivered_customer_date)), 'N1')  AS avg_delivery_days,

    FORMAT(MIN(DATEDIFF(DAY,
        order_purchase_timestamp,
        order_delivered_customer_date)), 'N0')  AS min_delivery_days,

    FORMAT(MAX(DATEDIFF(DAY,
        order_purchase_timestamp,
        order_delivered_customer_date)), 'N0')  AS max_delivery_days,

    FORMAT(100.0 * SUM(CASE 
        WHEN order_delivered_customer_date <= order_estimated_delivery_date THEN 1 
        ELSE 0 END) / COUNT(*), 'N2') + '%'    AS on_time_rate,

    FORMAT(100.0 * SUM(CASE 
        WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 1 
        ELSE 0 END) / COUNT(*), 'N2') + '%'    AS delayed_rate
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_purchase_timestamp IS NOT NULL;
GO

-- ============================================================
-- BONUS: WINDOW FUNCTIONS — ROW_NUMBER, RANK, DENSE_RANK
-- ============================================================
-- Window functions = group cheyyadam lekundane ranking ivvadam
-- ROW_NUMBER  = 1,2,3,4,5 (no ties)
-- RANK        = 1,2,2,4,5 (ties share rank, next rank skipped)
-- DENSE_RANK  = 1,2,2,3,4 (ties share rank, no skip)

WITH state_revenue AS (
    SELECT 
        c.customer_state,
        ROUND(SUM(oi.price + oi.freight_value), 2) AS revenue
    FROM orders o
    INNER JOIN customers c    ON o.customer_id  = c.customer_id
    INNER JOIN order_items oi ON o.order_id     = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_state
)
SELECT
    customer_state,
    FORMAT(revenue, 'N2')                                   AS revenue_R$,
    ROW_NUMBER() OVER (ORDER BY revenue DESC)               AS row_number,
    RANK()       OVER (ORDER BY revenue DESC)               AS rank,
    DENSE_RANK() OVER (ORDER BY revenue DESC)               AS dense_rank
FROM state_revenue
ORDER BY revenue DESC;
GO

PRINT '✅ ALL 10 BUSINESS QUESTIONS ANSWERED!';
PRINT 'Next: Build Power BI Dashboard!';
GO

