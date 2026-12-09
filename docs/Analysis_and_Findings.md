# Analysis and findings

## Second purchases often happen after the first month

4,252 of 5,875 customers placed a second eligible order over the observation window (72.4%). The median gap among customers who repeated was 56 days. The overall repeat rate gives early customers more time to return than late customers. Among 5,277 customers with at least 90 days of follow-up, 1,216 repeated within 30 days (23.0%), 791 on days 31–60 and 486 on days 61–90. In total, 47.2% repeated by day 90. The timing buckets use calendar days. See [overview](../reports/tables/overview.csv) and [follow-up counts](../reports/tables/follow_up_investigation.csv).

## Month-one retention by year

Across all 12 cohorts in 2010, 19.9% of customers ordered in the next calendar month (672 of 3,383). For the 10 cohorts in 2011 with full month-one data, the rate was 24.0% (316 of 1,317). The first cohort, from December 2009, had a rate of 35.3% (337 of 955) and may include customers who bought before the dataset starts. Seasonal buying, differences between customers, and missing purchase history can affect the comparison. See [cohort investigation](../reports/tables/month_one_investigation.csv) and [heatmap](../reports/figures/retention_heatmap.png).

## Champions accounted for most spending

Champions made up 1,300 customers (22.1%) and 68.3% of gross eligible spending. The rules for this group already favor customers who buy often and spend more. At the end of the dataset, 2,988 customers (50.9%) had gone at least 90 days without an eligible order. Of the 352 customers in the At risk group, 193 had last bought 90–365 days earlier. Their past eligible purchases totaled £583,298.78. See [segments](../reports/tables/rfm_segments.csv), [inactivity](../reports/tables/inactivity.csv) and [At risk investigation](../reports/tables/at_risk_investigation.csv).

## Three proposed actions

1. Test a follow-up message on days 31–60 after the first order. Randomly assign some customers to receive it and compare the share who place a second order within 90 days in both groups.
2. Track how many customers first buy each month and what share return the next month. Compare the same months in 2010–2011. Include earlier purchase history and how buyers found the store if that information is available.
3. Run a small win-back test for frequent buyers who last ordered 90–365 days ago. Compare repeat orders and net contribution with a group that received no message before expanding the test.

The data comes from one retailer that also sold to wholesalers. Missing customer IDs, purchases outside the date range, and uncertainty about duplicate lines can affect the results. Gross eligible value excludes cancellations and negative lines and can include fees. Inactivity shows how long it had been since a customer's last eligible order at the end of the dataset.
