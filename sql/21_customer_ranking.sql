SELECT customer_id, value_units, RANK() OVER (ORDER BY value_units DESC) AS spend_rank,
       DENSE_RANK() OVER (ORDER BY frequency DESC) AS frequency_rank
FROM dbo.CustomerActivity ORDER BY spend_rank, customer_id;
