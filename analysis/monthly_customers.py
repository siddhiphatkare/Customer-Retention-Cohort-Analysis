from common import TABLES, customers, orders, save, snapshot

def customer_months():
    frame = orders().merge(customers()[["customer_id", "first"]], on="customer_id",
                           validate="many_to_one")
    frame["month"] = frame.ordered_at.dt.to_period("M")
    frame["cohort"] = frame["first"].dt.to_period("M")
    return frame.groupby(["customer_id", "cohort", "month"], as_index=False).agg(
        orders=("invoice_id", "size"), value_units=("value_units", "sum"))

if __name__ == "__main__":
    frame = customer_months()
    frame["new_customers"] = frame.month.eq(frame.cohort).astype(int)
    monthly = frame.groupby("month", as_index=False).agg(
        customers=("customer_id", "size"), new_customers=("new_customers", "sum"),
        orders=("orders", "sum"), value_units=("value_units", "sum"))
    monthly["returning_customers"] = monthly.customers - monthly.new_customers
    monthly["partial"] = monthly.month.eq(snapshot().to_period("M"))
    assert monthly.new_customers.sum() == len(customers())
    save(monthly, TABLES / "monthly_customers.csv")
