# KPI Dictionary

## Customer Retention & Cohort Analysis

**Version:** 1.0  
**Dataset period:** 1 December 2009 to 9 December 2011

## 1. Dataset Overview

- Original invoice lines: **1,067,371**
- Eligible invoice lines: **776,621**
- Eligible orders: **36,905**
- Customers with eligible orders: **5,875**

One invoice can contain several lines. Count each eligible invoice once when counting orders.

## 2. Business Rules

- An eligible purchase has a valid invoice ID, customer ID, date and stock code. Quantity and unit price must be above zero. Cancellations and return lines are excluded.
- Eligible line value = Quantity × Unit price. Add eligible line values to get the order value. Spending is in GBP, before returns and refunds.
- A customer is new in the month of their first eligible order. They count as returning in any later month in which they order. Extra orders in the first month leave their status as new.

## 3. KPI Definitions

### KPI 1. Eligible Orders

Count of distinct eligible invoices.

**Value:** 36,905

### KPI 2. Unique Customers

Count of distinct customers with at least one eligible order.

**Value:** 5,875

### KPI 3. Repeat Purchase Rate

Customers with at least two eligible orders ÷ All eligible customers × 100

**Value:** 72.37% (4,252 of 5,875)

### KPI 4. Repeat Purchase Rate Within 90 Days

Customers who placed a second order within 90 days ÷ Customers with at least 90 days of follow-up × 100

**Value:** 47.2% (2,493 of 5,277)

Use only customers with at least 90 days of follow-up in both groups.

### KPI 5. Median Time to Second Purchase

Find the number of calendar days between the first and second eligible orders for each repeat buyer. Take the middle value. Orders on the same day have a gap of zero days.

**Value:** 56 days

### KPI 6. Purchase Frequency

Count eligible orders per customer. For the average, divide total eligible orders by total eligible customers.

**Value:** 6.28 orders per customer on average

### KPI 7. Cohort Retention

Group customers by the month of their first eligible order. For each later month, divide the number of cohort members who ordered by the original cohort size and multiply by 100. Count each member once per month.

**Example:** 35.3% of the December 2009 cohort ordered in month one (337 of 955).

Month zero is 100%. Future months and follow-up in the partial final month are blank. That final month's own month-zero cell is shown and flagged as partial.

### KPI 8. Gross Eligible Spending and Cohort Revenue

Gross eligible spending is the sum of eligible line values. For cohort revenue, group that spending by the customer's first purchase month and the month of each order.

**Total gross eligible spending:** GBP 17,337,724.75

### KPI 9. Customer Inactivity

Recency is the number of calendar days from a customer's last eligible order to 9 December 2011. A customer is counted as inactive at 90 days or more. They may still buy again.

**Value:** 2,988 customers (50.9%)

## 4. RFM Scoring

- **Recency:** Days since the last eligible order.
- **Frequency:** Number of eligible orders.
- **Monetary:** Total eligible spending.

Each measure is scored from 1 to 5. More recent orders, more orders and higher spending earn higher scores. The groups are as even as possible, with customer ID used to break ties.

| Segment | Rule | Customers | Share of spending |
|---|---|---:|---:|
| Champions | R, F and M are all 4 or 5 | 1,300 | 68.3% |
| At Risk | R is 1 or 2 and F is 4 or 5 | 352 | 6.3% |
| Recent | R is 4 or 5 and F is 1 or 2 | 442 | 2.1% |
| Other | Everyone else | 3,781 | 23.2% |

Spending share = Segment spending ÷ Total eligible spending × 100. Rounded shares may add up to slightly less than 100%.

## 5. Important Limitations

- The first order in the data may belong to an existing customer.
- Customers who first bought near the end of the dataset have less follow-up time.
- Monthly customer and revenue reports include the partial final month and flag it.

## 6. Validation

- SQL and Python matched on customer and order totals, repeat purchases, 325 cohort rows and 5,875 RFM assignments.
- Excel PivotTables checked customer counts, orders, gross eligible spending and 100% month-zero retention.
