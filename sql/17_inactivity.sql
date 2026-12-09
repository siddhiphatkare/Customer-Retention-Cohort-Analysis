WITH CustomerStatus AS (
    SELECT CASE WHEN recency >= 90 THEN 1 ELSE 0 END AS inactive_90,
           value_units
    FROM dbo.CustomerActivity
)
SELECT inactive_90, COUNT(*) AS customers, SUM(value_units) AS value_units
FROM CustomerStatus
GROUP BY inactive_90;
