import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd
import seaborn as sns
from common import FIGURES, TABLES

if __name__ == "__main__":
    FIGURES.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    matrix = pd.read_csv(TABLES / "retention_matrix.csv", index_col=0)
    fig, ax = plt.subplots(figsize=(12, 9), layout="constrained")
    sns.heatmap(matrix, ax=ax, cmap="Blues", vmin=0, vmax=1,
                cbar_kws={"format": PercentFormatter(1)})
    ax.set(title="Monthly customer retention", xlabel="Months since first purchase",
           ylabel="Acquisition month")
    fig.savefig(FIGURES / "retention_heatmap.png", dpi=160)
    plt.close(fig)
    segments = pd.read_csv(TABLES / "rfm_segments.csv").sort_values("revenue_share")
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    ax.barh(segments.segment, segments.revenue_share, color="#226b80")
    ax.xaxis.set_major_formatter(PercentFormatter(1))
    ax.set(title="Gross eligible spending by RFM segment", xlabel="Share of GBP value")
    fig.savefig(FIGURES / "rfm_revenue_share.png", dpi=160)
    plt.close(fig)
