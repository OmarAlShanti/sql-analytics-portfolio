-- 3. Cohort retention: % of each signup cohort still active
SELECT
    strftime('%Y-%m', signup_date) AS cohort,
    COUNT(*) AS signed_up,
    SUM(CASE WHEN churned = 0 THEN 1 ELSE 0 END) AS retained,
    ROUND(100.0 * SUM(CASE WHEN churned = 0 THEN 1 ELSE 0 END) / COUNT(*), 1) AS retention_pct
FROM customers
GROUP BY cohort
ORDER BY cohort;
