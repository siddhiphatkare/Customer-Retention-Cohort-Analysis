import numpy as np
import pandas as pd
from PIL import Image
from common import DATA, FIGURES, ROOT, TABLES

if __name__ == "__main__":
    overview = pd.read_csv(TABLES / "overview.csv").iloc[0]
    cohort = pd.read_csv(ROOT / "tableau/cohort_revenue_retention.csv", parse_dates=["cohort"])
    monthly = pd.read_csv(ROOT / "tableau/monthly_customers.csv")
    segments = pd.read_csv(ROOT / "tableau/rfm_segments.csv")
    cards = pd.read_csv(ROOT / "tableau/overview.csv").iloc[0]
    expected = pd.read_csv(TABLES / "sql_23_final_validation.csv").iloc[0]
    matrix = pd.read_csv(TABLES / "retention_matrix.csv", index_col="cohort")
    snapshot = pd.Timestamp((DATA / "snapshot.txt").read_text().strip())

    assert expected.customers == overview.customers
    assert expected.orders == overview.orders
    audit = pd.read_csv(TABLES / "cleaning_audit.csv").set_index("reason")
    assert expected.lines == audit.loc["eligible", "lines"]
    assert not cohort.duplicated(["cohort", "age"]).any()
    assert not monthly.month.duplicated().any()
    assert not segments.segment.duplicated().any()
    assert cohort.loc[cohort.age.eq(0), "size"].sum() == overview.customers
    assert cohort.loc[cohort.age.eq(0), "retention"].eq(1).all()
    assert cohort.loc[cohort.partial & cohort.age.gt(0), "retention"].isna().all()
    for acquisition, row in matrix.iterrows():
        age = (snapshot.to_period("M") - pd.Period(acquisition, freq="M")).n
        assert row.iloc[age + 1:].isna().all()
    assert monthly.customers.eq(monthly.new_customers + monthly.returning_customers).all()
    assert monthly.orders.sum() == cards.orders == overview.orders
    assert monthly.new_customers.sum() == segments.customers.sum() == cards.customers
    assert np.isclose(cards.repeat_rate, overview.repeat_rate)
    for series in [cohort.revenue_gbp, monthly.revenue_gbp, segments.revenue_gbp]:
        assert np.isclose(series.sum(), cards.revenue_gbp, rtol=0, atol=0.001)
    for name in ["retention_heatmap.png", "rfm_revenue_share.png"]:
        with Image.open(FIGURES / name) as figure:
            figure.verify()
    print("Final counts, dashboard CSV grains and totals, retention blanks and PNG files verified.")
