SELECT COUNT(*) AS customers, SUM(frequency) AS orders, SUM(value_units) AS value_units,
       SUM(CASE WHEN frequency >= 2 THEN 1 ELSE 0 END) AS repeat_customers
FROM dbo.CustomerActivity;
