CREATE OR ALTER VIEW dbo.CustomerActivity AS
SELECT customer_id, MIN(ordered_at) AS first_order, MAX(ordered_at) AS last_order,
       COUNT(*) AS frequency, SUM(value_units) AS value_units,
       DATEDIFF(day, MAX(ordered_at), s.as_of) AS recency
FROM dbo.Orders CROSS JOIN dbo.Snapshot AS s
GROUP BY customer_id, s.as_of;
GO
CREATE OR ALTER VIEW dbo.OrderSequence AS
SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY ordered_at, invoice_id) AS sequence,
       LAG(ordered_at) OVER (PARTITION BY customer_id ORDER BY ordered_at, invoice_id) AS prior_order,
       LEAD(ordered_at) OVER (PARTITION BY customer_id ORDER BY ordered_at, invoice_id) AS next_order
FROM dbo.Orders;
GO
-- Count each customer once per active month.
CREATE OR ALTER VIEW dbo.CustomerMonths AS
WITH OrderMonths AS (
    SELECT orders.customer_id,
           DATEFROMPARTS(YEAR(activity.first_order), MONTH(activity.first_order), 1) AS cohort,
           DATEFROMPARTS(YEAR(orders.ordered_at), MONTH(orders.ordered_at), 1) AS activity_month,
           orders.value_units
    FROM dbo.Orders AS orders
    JOIN dbo.CustomerActivity AS activity ON orders.customer_id = activity.customer_id
)
SELECT customer_id, cohort, activity_month,
       COUNT(*) AS orders, SUM(value_units) AS value_units
FROM OrderMonths
GROUP BY customer_id, cohort, activity_month;
GO
CREATE OR ALTER VIEW dbo.CohortHistory AS
-- Keep the starting cohort size as the denominator.
WITH Sizes AS (
    SELECT cohort, COUNT(*) AS size FROM dbo.CustomerMonths
    WHERE cohort = activity_month GROUP BY cohort
), CohortMonths AS (
    -- Start at month zero, then add a row for each observed month.
    SELECT cohort, size, cohort AS activity_month, 0 AS age,
           DATEFROMPARTS(YEAR(as_of), MONTH(as_of), 1) AS final_month
    FROM Sizes CROSS JOIN dbo.Snapshot
    UNION ALL
    SELECT cohort, size, DATEADD(month, 1, activity_month), age + 1, final_month
    FROM CohortMonths
    WHERE activity_month < final_month
), Activity AS (
    SELECT cohort, activity_month, COUNT(*) AS active, SUM(value_units) AS value_units
    FROM dbo.CustomerMonths GROUP BY cohort, activity_month
)
SELECT c.cohort, c.age, COALESCE(a.active, 0) AS active,
       COALESCE(a.value_units, 0) AS value_units, c.size,
       CASE WHEN c.activity_month = c.final_month THEN 1 ELSE 0 END AS partial,
       CASE WHEN c.activity_month < c.final_month OR c.age = 0
            THEN CAST(COALESCE(a.active, 0) AS decimal(22,12)) / c.size END AS retention
FROM CohortMonths AS c
LEFT JOIN Activity AS a ON a.cohort = c.cohort AND a.activity_month = c.activity_month;
GO
-- Give the best fifth of customers a score of 5.
CREATE OR ALTER VIEW dbo.Rfm AS
WITH Scores AS (
    SELECT *, 6 - NTILE(5) OVER (ORDER BY recency, customer_id) AS r,
           6 - NTILE(5) OVER (ORDER BY frequency DESC, customer_id) AS f,
           6 - NTILE(5) OVER (ORDER BY value_units DESC, customer_id) AS m
    FROM dbo.CustomerActivity
)
SELECT *, CASE WHEN r >= 4 AND f >= 4 AND m >= 4 THEN 'Champions'
               WHEN r <= 2 AND f >= 4 THEN 'At risk'
               WHEN r >= 4 AND f <= 2 THEN 'Recent'
               ELSE 'Other' END AS segment
FROM Scores;
GO
