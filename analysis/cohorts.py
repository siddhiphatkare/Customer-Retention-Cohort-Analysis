import pandas as pd
from common import TABLES, customers, save, snapshot
from monthly_customers import customer_months

if __name__ == "__main__":
    frame = customer_months()
    frame["age"] = frame.month.astype("int64") - frame.cohort.astype("int64")
    history = frame.groupby(["cohort", "age"]).agg(
        active=("customer_id", "size"), value_units=("value_units", "sum"))
    sizes = customers()["first"].dt.to_period("M").value_counts().sort_index()
    end = snapshot().to_period("M")
    observed = [(cohort, age) for cohort in sizes.index
                for age in range((end - cohort).n + 1)]
    # Fill observed months with no purchases with zero.
    result = history.reindex(pd.MultiIndex.from_tuples(observed, names=["cohort", "age"]),
                             fill_value=0).reset_index()
    result["size"] = result.cohort.map(sizes)
    result["partial"] = [cohort + age == end for cohort, age in observed]
    # Hide partial follow-up but keep month zero.
    result["retention"] = (result.active / result["size"]).where(~result.partial | result.age.eq(0))
    matrix = result.pivot(index="cohort", columns="age", values="retention")
    assert matrix[0].eq(1).all()
    assert result.active.le(result["size"]).all()
    assert result.value_units.sum() == customers().value_units.sum()
    save(result, TABLES / "cohort_revenue_retention.csv")
    save(matrix, TABLES / "retention_matrix.csv", index=True)
