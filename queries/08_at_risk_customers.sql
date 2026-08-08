-- 8. At-risk customers: active customers with revenue trending down
--    (less than half their monthly average in the most recent 3 months)
WITH monthly_avg AS (
    SELECT customer_id, AVG(amount) AS avg_amount
    FROM orders
    GROUP BY customer_id
),
recent AS (
    SELECT o.customer_id, SUM(o.amount) AS recent_amount
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_date >= date('now', '-3 months')
      AND c.churned = 0
    GROUP BY o.customer_id
)
SELECT
    c.customer_id,
    c.name,
    c.segment,
    ROUND(m.avg_amount, 0) AS monthly_avg,
    ROUND(r.recent_amount, 0) AS recent_3m
FROM customers c
JOIN monthly_avg m ON c.customer_id = m.customer_id
JOIN recent r ON c.customer_id = r.customer_id
WHERE r.recent_amount < m.avg_amount * 1.5  -- below 1.5x one month's average
ORDER BY r.recent_amount ASC
LIMIT 20;
