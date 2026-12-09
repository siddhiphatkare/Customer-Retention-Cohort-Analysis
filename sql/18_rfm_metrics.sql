SELECT customer_id, recency, frequency, value_units / 10000.0 AS monetary_gbp
FROM dbo.CustomerActivity ORDER BY customer_id;
