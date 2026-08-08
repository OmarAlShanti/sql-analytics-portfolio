-- 6. Customer lifetime value (LTV) by segment: total orders per customer
SELECT
    c.segment,
    ROUND(AVG(cust_rev.total), 0) AS avg_ltv,
    ROUND(MAX(cust_rev.total), 0) AS max_ltv
FROM customers c
JOIN (
    SELECT customer_id, SUM(amount) AS total
    FROM orders
    GROUP BY customer_id
) cust_rev ON c.customer_id = cust_rev.customer_id
GROUP BY c.segment
ORDER BY avg_ltv DESC;
