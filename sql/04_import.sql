SET XACT_ABORT ON;
IF NOT EXISTS (SELECT 1 FROM #Customers)
    OR NOT EXISTS (SELECT 1 FROM #Orders)
    OR NOT EXISTS (SELECT 1 FROM #PurchaseLines)
    OR (SELECT COUNT(*) FROM #Snapshot) <> 1
    THROW 50001, 'Expected nonempty staging and one snapshot date.', 1;

BEGIN TRANSACTION;
DECLARE @lock_result int;
EXEC @lock_result = sp_getapplock @Resource = 'CustomerRetentionCohortsImport',
    @LockMode = 'Exclusive', @LockTimeout = 30000;
IF @lock_result < 0
    THROW 50007, 'Could not obtain the project import lock.', 1;
-- Delete child rows first to respect foreign keys.
DELETE FROM dbo.PurchaseLines;
DELETE FROM dbo.Orders;
DELETE FROM dbo.Customers;
DELETE FROM dbo.Snapshot;

INSERT dbo.Customers SELECT customer_id FROM #Customers;
INSERT dbo.Orders SELECT invoice_id, customer_id, ordered_at, line_count, value_units FROM #Orders;
INSERT dbo.PurchaseLines
SELECT line_id, invoice_id, stock_code, quantity, price_units FROM #PurchaseLines;
INSERT dbo.Snapshot SELECT 1, as_of FROM #Snapshot;

IF EXISTS (
    SELECT 1
    FROM dbo.Orders o
    LEFT JOIN (
        SELECT invoice_id, COUNT(*) AS lines, SUM(quantity * price_units) AS units
        FROM dbo.PurchaseLines GROUP BY invoice_id
    ) AS a ON o.invoice_id = a.invoice_id
    WHERE a.lines IS NULL OR a.lines <> o.line_count OR a.units <> o.value_units
)
    THROW 50002, 'Order and line totals differ.', 1;
IF EXISTS (
    SELECT 1 FROM dbo.Orders CROSS JOIN dbo.Snapshot WHERE CAST(ordered_at AS date) > as_of
)
    THROW 50003, 'Order date exceeds observation window.', 1;
COMMIT;
