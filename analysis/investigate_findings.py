import pandas as pd
from common import TABLES, customers, save, snapshot

if __name__ == "__main__":
    cohort = pd.read_csv(TABLES / "cohort_revenue_retention.csv")
    one = cohort.loc[cohort.age.eq(1) & ~cohort.partial].copy()
    one["year"] = one.cohort.str[:4]
    summary = one.groupby("year", as_index=False).agg(
        cohorts=("cohort", "size"), customers=("size", "sum"), active=("active", "sum"))
    summary["weighted_month_one"] = summary.active / summary.customers
    save(summary, TABLES / "month_one_investigation.csv")

    frame = pd.read_csv(TABLES / "customer_rfm.csv")
    at_risk = frame.loc[frame.segment.eq("At risk")]
    priority = at_risk.loc[at_risk.recency.between(90, 365)]
    save(pd.DataFrame([{"segment": "At risk", "customers": len(at_risk),
                        "active_90_to_365_days_ago": len(priority),
                        "priority_value_units": priority.value_units.sum(),
                        "value_units": at_risk.value_units.sum()}]),
         TABLES / "at_risk_investigation.csv")

    gaps = pd.read_csv(TABLES / "second_purchase.csv")
    gaps = gaps.merge(customers()[["customer_id", "first"]], on="customer_id")
    observed = (snapshot() - gaps["first"].dt.normalize()).dt.days
    eligible = gaps.loc[observed.ge(90)]
    buckets = pd.cut(eligible.days.fillna(float("inf")),
                     [-1, 30, 60, 90, float("inf")],
                     labels=["0–30", "31–60", "61–90", "No repeat by day 90"])
    save(buckets.value_counts(sort=False).rename("customers").rename_axis("days").reset_index(),
         TABLES / "follow_up_investigation.csv")
