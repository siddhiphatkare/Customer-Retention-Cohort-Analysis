SELECT customer_id, cohort, activity_month, DATEDIFF(month, cohort, activity_month) AS age
FROM dbo.CustomerMonths ORDER BY cohort, activity_month, customer_id;
