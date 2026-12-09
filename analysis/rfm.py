import numpy as np
from common import TABLES, customers, save

if __name__ == "__main__":
    frame = customers()
    for field, score, ascending in [("recency", "r", True), ("frequency", "f", False),
                                    ("value_units", "m", False)]:
        # Use customer ID to break ties.
        ranked = frame.sort_values([field, "customer_id"], ascending=[ascending, True])
        for number, bucket in enumerate(np.array_split(ranked.index.to_numpy(), 5), start=1):
            frame.loc[bucket, score] = 6 - number
        frame[score] = frame[score].astype(int)
    champions = frame.r.ge(4) & frame.f.ge(4) & frame.m.ge(4)
    at_risk = frame.r.le(2) & frame.f.ge(4)
    recent = frame.r.ge(4) & frame.f.le(2)
    frame["segment"] = np.select(
        [champions, at_risk, recent],
        ["Champions", "At risk", "Recent"],
        default="Other",
    )
    totals = frame.groupby("segment", as_index=False).agg(
        customers=("customer_id", "size"), value_units=("value_units", "sum"),
        median_recency=("recency", "median"))
    totals["revenue_share"] = totals.value_units / frame.value_units.sum()
    assert totals.customers.sum() == len(frame)
    assert np.isclose(totals.revenue_share.sum(), 1)
    save(frame, TABLES / "customer_rfm.csv")
    save(totals, TABLES / "rfm_segments.csv")
