SELECT cohort, age, value_units / 10000.0 AS revenue_gbp, partial
FROM dbo.CohortHistory ORDER BY cohort, age;
