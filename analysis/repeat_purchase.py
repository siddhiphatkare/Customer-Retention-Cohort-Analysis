import pandas as pd
from common import TABLES, customers, orders, save, snapshot

if __name__ == "__main__":
    order_rows = orders()
    # Order numbering starts at zero.
    order_position = order_rows.groupby("customer_id").cumcount()
    second = order_rows.loc[order_position.eq(1), ["customer_id", "ordered_at"]]
    joined = customers().merge(second, how="left", on="customer_id", validate="one_to_one")
    first_purchase_day = joined["first"].dt.normalize()
    second_purchase_day = joined.ordered_at.dt.normalize()
    joined["days"] = (second_purchase_day - first_purchase_day).dt.days
    # Keep customers with a full 90 days of follow-up.
    has_90_days = (snapshot() - first_purchase_day).dt.days.ge(90)
    repeat_buyer = joined.frequency.ge(2)
    assert joined.days.notna().equals(repeat_buyer)
    assert joined.days.dropna().ge(0).all()
    save(joined[["customer_id", "days"]], TABLES / "second_purchase.csv")
    save(joined.groupby("frequency").size().rename("customers").reset_index(),
         TABLES / "purchase_frequency.csv")
    overview = {
        "customers": len(joined),
        "orders": int(joined.frequency.sum()),
        "value_units": int(joined.value_units.sum()),
        "repeat_customers": int(repeat_buyer.sum()),
        "repeat_rate": repeat_buyer.mean(),
        "mean_frequency": joined.frequency.mean(),
        "median_days": joined.days.median(),
        "eligible_90": int(has_90_days.sum()),
        "repeat_by_30": int((has_90_days & joined.days.le(30)).sum()),
        "repeat_by_90": int((has_90_days & joined.days.le(90)).sum()),
    }
    save(pd.DataFrame([overview]), TABLES / "overview.csv")
