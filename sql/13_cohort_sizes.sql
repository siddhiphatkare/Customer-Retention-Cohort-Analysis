SELECT cohort, COUNT(*) AS size FROM dbo.CustomerMonths
WHERE activity_month = cohort GROUP BY cohort ORDER BY cohort;
