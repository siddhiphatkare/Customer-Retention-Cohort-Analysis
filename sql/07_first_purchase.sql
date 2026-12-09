SELECT customer_id, invoice_id, ordered_at AS first_order, next_order
FROM dbo.OrderSequence WHERE sequence = 1 ORDER BY customer_id;
