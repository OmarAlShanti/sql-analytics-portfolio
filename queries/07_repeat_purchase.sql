-- 7. Repeat purchase behavior: how many customers ordered more than once
SELECT
    CASE
        WHEN order_count = 1 THEN '1 order'
        WHEN order_count <= 3 THEN '2-3 orders'
        WHEN order_count <= 6 THEN '4-6 orders'
        ELSE '7+ orders'
    END AS order_bucket,
    COUNT(*) AS customers
FROM (
    SELECT customer_id, COUNT(*) AS order_count
    FROM orders
    GROUP BY customer_id
)
GROUP BY order_bucket
ORDER BY MIN(order_count);
