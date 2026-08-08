-- 4. Revenue by segment and month (orders)
SELECT
    c.segment,
    strftime('%Y-%m', o.order_date) AS order_month,
    ROUND(SUM(o.amount), 0) AS revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.segment, order_month
ORDER BY order_month, c.segment;
