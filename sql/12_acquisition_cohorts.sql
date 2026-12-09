SELECT customer_id, cohort FROM dbo.CustomerMonths
WHERE activity_month = cohort ORDER BY customer_id;
