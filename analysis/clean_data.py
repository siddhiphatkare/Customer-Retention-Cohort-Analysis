import numpy as np
import pandas as pd
from common import DATA, TABLES, save
from investigate_anomalies import flags

def main():
    raw = pd.read_pickle(DATA / "source.pkl")
    checks = flags(raw)
    reason = pd.Series("eligible", index=raw.index)
    # Give each row one exclusion reason.
    for name in checks:
        reason.loc[reason.eq("eligible") & checks[name]] = name
    clean = raw.loc[reason.eq("eligible")].copy()
    clean["invoice_id"] = clean.invoice_id.str.strip()
    # Check for mixed customers or times on one invoice.
    headers = clean.groupby("invoice_id").agg(
        ids=("customer_id", "nunique"), timestamps=("ordered_at", "nunique"))
    conflicts = headers.index[(headers.ids > 1) | (headers.timestamps > 1)]
    conflict_lines = clean.invoice_id.isin(conflicts)
    reason.loc[clean.index[conflict_lines]] = "conflicting_header"
    clean = clean.loc[~conflict_lines].copy()
    clean["customer_id"] = clean.customer_id.astype("int64")
    # Use whole units of ?0.0001 for exact totals.
    scaled_price = clean.price * 10_000
    assert np.allclose(scaled_price, scaled_price.round(), rtol=0, atol=1e-6)
    clean["price_units"] = scaled_price.round().astype("int64")
    clean["value_units"] = clean.quantity * clean.price_units
    clean.insert(0, "line_id", clean.index + 1)

    # Roll up line items to one row per order.
    order_rows = clean.groupby("invoice_id", as_index=False).agg(
        customer_id=("customer_id", "first"), ordered_at=("ordered_at", "first"),
        line_count=("line_id", "size"), value_units=("value_units", "sum"))
    assert order_rows.invoice_id.is_unique
    assert order_rows.line_count.sum() == len(clean)
    assert order_rows.value_units.sum() == clean.value_units.sum()
    assert reason.value_counts().sum() == len(raw)
    assert set(clean.customer_id) == set(order_rows.customer_id)
    save(order_rows, DATA / "orders.csv")
    save(clean[["line_id", "invoice_id", "stock_code", "quantity", "price_units"]],
         DATA / "purchase_lines.csv")
    save(order_rows[["customer_id"]].drop_duplicates().sort_values("customer_id"),
         DATA / "customers.csv")
    audit = reason.value_counts().rename("lines").rename_axis("reason").reset_index()
    save(audit, TABLES / "cleaning_audit.csv")
    (DATA / "snapshot.txt").write_text(str(raw.ordered_at.max().date()))
    print(f"{len(clean):,} eligible lines, {len(order_rows):,} orders, "
          f"{order_rows.customer_id.nunique():,} customers, "
          f"GBP {order_rows.value_units.sum() / 10_000:,.2f}")

if __name__ == "__main__":
    main()
