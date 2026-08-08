-- 1. Monthly recurring revenue (MRR) by signup cohort
SELECT
    strftime('%Y-%m', signup_date) AS cohort,
    COUNT(*) AS customers,
    SUM(CASE WHEN churned = 0 THEN 1 ELSE 0 END) AS active_customers
FROM customers
GROUP BY cohort
ORDER BY cohort;
