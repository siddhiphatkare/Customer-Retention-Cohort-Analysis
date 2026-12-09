import pandas as pd
from common import DATA, TABLES, save

def flags(raw):
    invoice = raw.invoice_id.astype("string").str.strip()
    return pd.DataFrame({
        "duplicate": raw.duplicated(),
        "cancellation": invoice.str.upper().str.startswith("C", na=False),
        "nonpositive_quantity": raw.quantity.le(0) | raw.quantity.isna(),
        "nonpositive_price": raw.price.le(0) | raw.price.isna(),
        "missing_customer": raw.customer_id.isna(),
        "invalid_customer": raw.customer_id.notna() & (
            raw.customer_id.le(0) | raw.customer_id.mod(1).ne(0)),
        "invalid_date": raw.ordered_at.isna(),
        "invalid_invoice": ~invoice.str.fullmatch(r"[0-9]{6}", na=False),
        "missing_stock": raw.stock_code.astype("string").str.strip().fillna("").eq("")
    })

def main():
    raw = pd.read_pickle(DATA / "source.pkl")
    checks = flags(raw)
    save(checks.sum().rename("lines").rename_axis("flag").reset_index(),
         TABLES / "anomalies.csv")
    save(pd.crosstab(checks.cancellation, checks.nonpositive_quantity).reset_index(),
         TABLES / "cancellation_quantity.csv")
    print(checks.sum().to_string())

if __name__ == "__main__":
    main()
