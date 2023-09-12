import json, os, pandas as pd
from scripts.utils import get_logger, safe_to_csv
logger = get_logger(__name__)

def extract_orders():
    sample = os.path.join(os.path.dirname(__file__), "..", "sample_data", "orders.json")
    with open(sample, "r") as f:
        data = json.load(f)
    df = pd.DataFrame(data["orders"])
    safe_to_csv(df, "orders_raw.csv")
    logger.info("Extracted %d orders.", len(df))
    return df

if __name__ == "__main__":
    extract_orders()
