from pathlib import Path
import os
from tempfile import NamedTemporaryFile
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
DATA = ROOT / "data/processed"
TABLES = ROOT / "reports/tables"
FIGURES = ROOT / "reports/figures"
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".venv/matplotlib"))

def save(frame, path, index=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as temporary:
        temporary_path = Path(temporary.name)
    try:
        frame.to_csv(temporary_path, index=index)
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)

def orders():
    return pd.read_csv(DATA / "orders.csv", parse_dates=["ordered_at"]).sort_values(
        ["customer_id", "ordered_at", "invoice_id"]
    )

def snapshot():
    return pd.Timestamp((DATA / "snapshot.txt").read_text().strip())

def customers():
    return pd.read_csv(TABLES / "customer_activity.csv", parse_dates=["first", "last"])
