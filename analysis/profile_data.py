import hashlib
import json
from zipfile import ZipFile
import pandas as pd
from common import RAW, DATA, TABLES, save

COLUMNS = ["invoice_id", "stock_code", "description", "quantity", "ordered_at",
           "price", "customer_id", "country"]

def main():
    archive = RAW / "online_retail_ii.zip"
    workbook = RAW / "online_retail_II.xlsx"
    if not workbook.exists():
        with ZipFile(archive) as source:
            assert source.testzip() is None, "UCI archive failed its CRC check"
            workbook.write_bytes(source.read("online_retail_II.xlsx"))
    with pd.ExcelFile(workbook) as book:
        sheets = []
        for name in book.sheet_names:
            sheet = book.parse(name, dtype={"Invoice": str, "StockCode": str})
            assert list(sheet) == ["Invoice", "StockCode", "Description", "Quantity",
                                   "InvoiceDate", "Price", "Customer ID", "Country"]
            sheet.columns = COLUMNS
            sheets.append(sheet)
        print(dict(zip(book.sheet_names, map(len, sheets))))
    raw = pd.concat(sheets, ignore_index=True)
    assert len(raw) == 1_067_371
    raw["ordered_at"] = pd.to_datetime(raw["ordered_at"], errors="coerce")
    DATA.mkdir(parents=True, exist_ok=True)
    raw.to_pickle(DATA / "source.pkl")
    save(pd.DataFrame({"dtype": raw.dtypes.astype(str), "missing": raw.isna().sum(),
                       "distinct": raw.nunique()}).rename_axis("field").reset_index(),
         TABLES / "field_profile.csv")
    profile = dict(rows=len(raw), columns=len(raw.columns), duplicate_rows=int(raw.duplicated().sum()),
                   first=str(raw.ordered_at.min()), last=str(raw.ordered_at.max()),
                   quantity_min=int(raw.quantity.min()), quantity_max=int(raw.quantity.max()),
                   price_min=float(raw.price.min()), price_max=float(raw.price.max()),
                   sha256=hashlib.file_digest(workbook.open("rb"), "sha256").hexdigest())
    (TABLES / "profile.json").write_text(json.dumps(profile, indent=2))
    print(profile)

if __name__ == "__main__":
    main()
