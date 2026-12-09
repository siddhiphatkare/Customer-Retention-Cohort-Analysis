WITH CustomerCounts AS (
    SELECT COUNT(*) AS customers,
           SUM(CASE WHEN frequency >= 2 THEN 1 ELSE 0 END) AS repeats
    FROM dbo.CustomerActivity
)
SELECT customers, repeats,
       CAST(repeats AS decimal(18,12)) / NULLIF(customers, 0) AS repeat_rate
FROM CustomerCounts;
