SELECT segment, COUNT(*) AS customers, SUM(value_units) AS value_units,
       CAST(SUM(value_units) AS decimal(26,12)) / (SELECT SUM(value_units) FROM dbo.Rfm) AS revenue_share
FROM dbo.Rfm GROUP BY segment ORDER BY segment;
