IF EXISTS (SELECT 1 FROM dbo.CohortHistory WHERE (age = 0 AND retention <> 1) OR active > size)
    THROW 50004, 'Invalid cohort counts.', 1;
IF (SELECT SUM(value_units) FROM dbo.CohortHistory) <> (SELECT SUM(value_units) FROM dbo.Orders)
    THROW 50005, 'Cohort and order revenue differ.', 1;
IF EXISTS (
    SELECT l.invoice_id FROM dbo.PurchaseLines l JOIN dbo.Orders o ON l.invoice_id = o.invoice_id
    GROUP BY l.invoice_id HAVING COUNT(*) <> MAX(o.line_count)
)
    THROW 50006, 'Invalid line count.', 1;
DBCC CHECKCONSTRAINTS WITH ALL_CONSTRAINTS;
SELECT (SELECT COUNT(*) FROM dbo.Customers) AS customers,
       (SELECT COUNT(*) FROM dbo.Orders) AS orders,
       (SELECT COUNT(*) FROM dbo.PurchaseLines) AS lines;
