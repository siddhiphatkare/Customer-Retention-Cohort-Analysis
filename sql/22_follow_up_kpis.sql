WITH Mature AS (
    SELECT DATEDIFF(day, ordered_at, next_order) AS days
    FROM dbo.OrderSequence CROSS JOIN dbo.Snapshot
    WHERE sequence = 1 AND DATEDIFF(day, ordered_at, as_of) >= 90
)
SELECT COUNT(*) AS eligible_90, SUM(CASE WHEN days <= 30 THEN 1 ELSE 0 END) AS repeat_by_30,
       SUM(CASE WHEN days <= 90 THEN 1 ELSE 0 END) AS repeat_by_90 FROM Mature;
