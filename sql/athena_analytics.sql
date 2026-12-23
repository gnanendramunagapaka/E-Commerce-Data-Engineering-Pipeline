
-- ============================================================
-- E-Commerce Data Engineering Pipeline
-- Amazon Athena Analytical Queries
-- Database: olist_ecommerce_db
-- Dataset: Olist Brazilian E-Commerce
-- ============================================================


-- QUERY 1: Monthly Revenue Analysis

WITH orders AS (
    SELECT
        order_id,
        SUBSTR(order_purchase_timestamp, 1, 7) AS order_month
    FROM orders_csv_test
    WHERE "$path" LIKE '%olist_orders_dataset.csv'
),
payments AS (
    SELECT
        order_id,
        SUM(TRY_CAST(payment_value AS DOUBLE)) AS total_payment
    FROM payments_csv_test
    WHERE "$path" LIKE '%olist_order_payments_dataset.csv'
    GROUP BY order_id
)
SELECT
    o.order_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(p.total_payment), 2) AS monthly_revenue_brl
FROM orders o
JOIN payments p
    ON o.order_id = p.order_id
GROUP BY o.order_month
ORDER BY o.order_month;


-- QUERY 2: Top 10 Products by Revenue

WITH order_items AS (
    SELECT
        order_id,
        product_id,
        TRY_CAST(price AS DOUBLE) AS price
    FROM order_items_csv_test
    WHERE "$path" LIKE '%olist_order_items_dataset.csv'
),
products AS (
    SELECT
        product_id,
        product_category_name
    FROM products_csv_test
    WHERE "$path" LIKE '%olist_products_dataset.csv'
)
SELECT
    oi.product_id,
    COALESCE(p.product_category_name, 'Unknown') AS product_category,
    COUNT(*) AS total_items_sold,
    ROUND(SUM(oi.price), 2) AS total_revenue_brl
FROM order_items oi
LEFT JOIN products p
    ON oi.product_id = p.product_id
GROUP BY
    oi.product_id,
    p.product_category_name
ORDER BY total_revenue_brl DESC
LIMIT 10;


-- QUERY 3: Top 10 Sellers by Revenue

WITH order_items AS (
    SELECT
        seller_id,
        TRY_CAST(price AS DOUBLE) AS price
    FROM order_items_csv_test
    WHERE "$path" LIKE '%olist_order_items_dataset.csv'
),
sellers AS (
    SELECT
        seller_id,
        seller_city,
        seller_state
    FROM sellers_csv_test
    WHERE "$path" LIKE '%olist_sellers_dataset.csv'
)
SELECT
    oi.seller_id,
    s.seller_city,
    s.seller_state,
    COUNT(*) AS total_items_sold,
    ROUND(SUM(oi.price), 2) AS total_revenue_brl
FROM order_items oi
LEFT JOIN sellers s
    ON oi.seller_id = s.seller_id
GROUP BY
    oi.seller_id,
    s.seller_city,
    s.seller_state
ORDER BY total_revenue_brl DESC
LIMIT 10;


-- QUERY 4: Payment Method Analysis

WITH payments AS (
    SELECT
        payment_type,
        TRY_CAST(payment_value AS DOUBLE) AS payment_value
    FROM payments_csv_test
    WHERE "$path" LIKE '%olist_order_payments_dataset.csv'
)
SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(payment_value), 2) AS total_payment_brl,
    ROUND(
        100.0 * SUM(payment_value) /
        SUM(SUM(payment_value)) OVER (),
        2
    ) AS revenue_percentage
FROM payments
GROUP BY payment_type
ORDER BY total_payment_brl DESC;


-- QUERY 5: Order Status Distribution

SELECT
    order_status,
    COUNT(*) AS total_orders,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM orders_csv_test
WHERE "$path" LIKE '%olist_orders_dataset.csv'
GROUP BY order_status
ORDER BY total_orders DESC;


-- QUERY 6: Delivery Performance Analysis

WITH delivery_data AS (
    SELECT
        order_id,
        TRY_CAST(
            order_purchase_timestamp AS TIMESTAMP
        ) AS purchase_date,
        TRY_CAST(
            order_delivered_customer_date AS TIMESTAMP
        ) AS delivered_date,
        TRY_CAST(
            order_estimated_delivery_date AS TIMESTAMP
        ) AS estimated_date
    FROM orders_csv_test
    WHERE "$path" LIKE '%olist_orders_dataset.csv'
      AND order_status = 'delivered'
)
SELECT
    COUNT(*) AS delivered_orders,

    ROUND(
        AVG(DATE_DIFF('day', purchase_date, delivered_date)),
        2
    ) AS avg_delivery_days,

    ROUND(
        AVG(DATE_DIFF('day', purchase_date, estimated_date)),
        2
    ) AS avg_estimated_days,

    COUNT_IF(delivered_date <= estimated_date)
        AS on_time_deliveries,

    COUNT_IF(delivered_date > estimated_date)
        AS late_deliveries,

    ROUND(
        100.0 * COUNT_IF(delivered_date <= estimated_date)
        / COUNT(*),
        2
    ) AS on_time_delivery_percentage

FROM delivery_data
WHERE purchase_date IS NOT NULL
  AND delivered_date IS NOT NULL
  AND estimated_date IS NOT NULL;
