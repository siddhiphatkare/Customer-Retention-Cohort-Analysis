SELECT frequency, COUNT(*) AS customers FROM dbo.CustomerActivity
GROUP BY frequency ORDER BY frequency;
