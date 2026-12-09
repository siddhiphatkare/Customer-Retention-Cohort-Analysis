SELECT activity_month AS month, COUNT(*) AS customers,
       SUM(CASE WHEN cohort = activity_month THEN 1 ELSE 0 END) AS new_customers,
       SUM(orders) AS orders, SUM(value_units) AS value_units,
       SUM(CASE WHEN cohort < activity_month THEN 1 ELSE 0 END) AS returning_customers
FROM dbo.CustomerMonths GROUP BY activity_month ORDER BY activity_month;
