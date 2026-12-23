
-- ==========================================
-- E-COMMERCE DATA ENGINEERING PIPELINE
-- PHASE 7: SQL ANALYTICS
-- ==========================================

-- Query 1: Overall Business Performance

SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(p.payment_value), 2) AS total_revenue,

    ROUND(
        SUM(p.payment_value) /
        NULLIF(COUNT(DISTINCT o.order_id), 0),
        2
    ) AS average_order_value,

    COUNT(DISTINCT o.customer_id) AS total_customers

FROM orders o
JOIN payments p
    ON o.order_id = p.order_id;


-- Query 2: Total Products and Sellers

SELECT
    (SELECT COUNT(*) FROM products) AS total_products,
    (SELECT COUNT(*) FROM sellers) AS total_sellers;

-- Query 3: Monthly Revenue Analysis

SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp) AS order_month,

    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(p.payment_value), 2) AS monthly_revenue

FROM orders o

JOIN payments p
    ON o.order_id = p.order_id

GROUP BY DATE_TRUNC(
    'month',
    o.order_purchase_timestamp
)

ORDER BY order_month;

-- Query 4: Top 10 Best-Selling Products

SELECT
    oi.product_id,

    COALESCE(
        p.product_category_name,
        'Unknown'
    ) AS product_category,

    COUNT(*) AS total_items_sold,

    ROUND(SUM(oi.price), 2) AS total_sales

FROM order_items oi

LEFT JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    oi.product_id,
    p.product_category_name

ORDER BY total_items_sold DESC

LIMIT 10;

-- Query 5: Top 10 Sellers by Sales

SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,

    COUNT(oi.order_id) AS total_items_sold,

    ROUND(SUM(oi.price), 2) AS total_sales

FROM sellers s

JOIN order_items oi
    ON s.seller_id = oi.seller_id

GROUP BY
    s.seller_id,
    s.seller_city,
    s.seller_state

ORDER BY total_sales DESC

LIMIT 10;

-- Query 6: Payment Method Analysis

SELECT
    payment_type,

    COUNT(*) AS total_payment_records,

    COUNT(DISTINCT order_id) AS total_orders,

    ROUND(SUM(payment_value), 2) AS total_payment_value,

    ROUND(AVG(payment_value), 2) AS average_payment_value

FROM payments

GROUP BY payment_type

ORDER BY total_payment_value DESC;

-- Query 7: Top 10 Customers by Spending

SELECT
    o.customer_id,
    c.customer_city,
    c.customer_state,

    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(p.payment_value), 2) AS total_spent

FROM orders o

JOIN customers c
    ON o.customer_id = c.customer_id

JOIN payments p
    ON o.order_id = p.order_id

GROUP BY
    o.customer_id,
    c.customer_city,
    c.customer_state

ORDER BY total_spent DESC

LIMIT 10;

-- Query 8: Delivery Performance Analysis

SELECT
    COUNT(*) AS delivered_orders,

    ROUND(
        AVG(
            EXTRACT(
                EPOCH FROM (
                    order_delivered_customer_date
                    - order_purchase_timestamp
                )
            ) / 86400
        ),
        2
    ) AS average_delivery_days,

    COUNT(*) FILTER (
        WHERE order_delivered_customer_date
              > order_estimated_delivery_date
    ) AS late_deliveries,

    COUNT(*) FILTER (
        WHERE order_delivered_customer_date
              <= order_estimated_delivery_date
    ) AS on_time_deliveries

FROM orders

WHERE order_delivered_customer_date IS NOT NULL;
