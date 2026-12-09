import pandas as pd
from pandas.testing import assert_frame_equal
from common import TABLES, save

def compare(python, sql, keys=(), columns=None):
    left = pd.read_csv(TABLES / f"{python}.csv")
    right = pd.read_csv(TABLES / f"sql_{sql}.csv")
    for col in ["cohort", "month"]:
        if col in right:
            right[col] = right[col].str[:7]
    if python == "second_purchase":
        left = left.dropna(subset=["days"])
    if "partial" in left:
        left["partial"] = left["partial"].astype(int)
    if 'inactive_90' in left:
        left['inactive_90'] = left['inactive_90'].astype(int)
    if columns is None:
        columns = right.columns.tolist()
    left, right = left[columns], right[columns]
    if keys:
        left, right = left.sort_values(list(keys)), right.sort_values(list(keys))
    assert_frame_equal(left.reset_index(drop=True), right.reset_index(drop=True),
                       check_dtype=False, atol=1e-9, rtol=1e-7)
    print(f"{python}: {len(left):,} matching rows")
    return {"check": sql, "python_output": python, "matched_rows": len(left)}

if __name__ == "__main__":
    checks = [
        compare("overview", "06_overview"),
        compare("monthly_customers", "08_monthly_customers", ["month"]),
        compare("overview", "09_repeat_purchase", columns=["customers", "repeat_rate"]),
        compare("purchase_frequency", "10_purchase_frequency", ["frequency"]),
        compare("second_purchase", "11_second_purchase", ["customer_id"]),
        compare("cohort_revenue_retention", "15_retention", ["cohort", "age"]),
        compare('inactivity', '17_inactivity', ['inactive_90']),
        compare("customer_rfm", "19_rfm_scores", ["customer_id"]),
        compare("rfm_segments", "20_rfm_segments", ["segment"]),
        compare("overview", "22_follow_up_kpis"),
    ]

    save(pd.DataFrame(checks), TABLES / "reconciliation.csv")
