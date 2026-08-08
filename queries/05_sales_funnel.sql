-- 5. Sales pipeline funnel (count and total value by stage)
SELECT
    stage,
    COUNT(*) AS deals,
    ROUND(SUM(amount), 0) AS total_value
FROM deals
GROUP BY stage
ORDER BY CASE stage
    WHEN 'appointmentscheduled' THEN 1
    WHEN 'qualified' THEN 2
    WHEN 'proposal' THEN 3
    WHEN 'closedwon' THEN 4
    WHEN 'closedlost' THEN 5
END;
