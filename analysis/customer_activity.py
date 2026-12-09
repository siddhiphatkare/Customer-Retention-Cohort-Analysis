from common import TABLES, orders, save, snapshot

if __name__ == "__main__":
    activity = orders().groupby("customer_id", as_index=False).agg(
        first=("ordered_at", "min"), last=("ordered_at", "max"),
        frequency=("invoice_id", "size"), value_units=("value_units", "sum"))
    activity["recency"] = (snapshot() - activity["last"].dt.normalize()).dt.days
    activity["inactive_90"] = activity.recency.ge(90)
    activity["spend_rank"] = activity.value_units.rank(method="min", ascending=False).astype(int)
    assert activity.recency.ge(0).all()
    save(activity, TABLES / "customer_activity.csv")
    save(activity.groupby("inactive_90").agg(customers=("customer_id", "size"),
         value_units=("value_units", "sum")).reset_index(), TABLES / "inactivity.csv")
