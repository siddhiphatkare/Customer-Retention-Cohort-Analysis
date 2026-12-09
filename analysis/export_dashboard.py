import pandas as pd
from common import ROOT, TABLES, save

if __name__ == "__main__":
    for name in ["overview", "monthly_customers", "cohort_revenue_retention", "rfm_segments"]:
        frame = pd.read_csv(TABLES / f"{name}.csv")
        frame["revenue_gbp"] = frame.pop("value_units") / 10_000
        for column in ["cohort", "month"]:
            if column in frame:
                frame[column] += "-01"
        save(frame, ROOT / "tableau" / f"{name}.csv")
    (ROOT / 'excel').mkdir(exist_ok=True)
    with pd.ExcelWriter(ROOT / "excel/Retention_Validation.xlsx", engine="openpyxl") as book:
        for name in ["monthly_customers", "cohort_revenue_retention", "rfm_segments"]:
            frame = pd.read_csv(ROOT / "tableau" / f"{name}.csv")
            frame.to_excel(book, sheet_name={"monthly_customers": "Monthly",
                "cohort_revenue_retention": "Cohorts", "rfm_segments": "Segments"}[name], index=False)
        rfms = pd.read_csv(TABLES / "customer_rfm.csv")
        rfms["revenue_gbp"] = rfms.pop("value_units") / 10_000
        rfms.to_excel(book, sheet_name="Customers", index=False)
