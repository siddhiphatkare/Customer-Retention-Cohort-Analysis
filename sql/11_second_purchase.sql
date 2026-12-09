-- On the second order, the previous date is the first order date.
SELECT customer_id,
       DATEDIFF(day, prior_order, ordered_at) AS days
FROM dbo.OrderSequence
WHERE sequence = 2
ORDER BY customer_id;
