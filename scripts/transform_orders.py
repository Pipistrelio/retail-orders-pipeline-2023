import pandas as pd
from scripts.utils import get_logger, safe_to_csv
logger = get_logger(__name__)

def transform_orders():
    df = pd.read_csv("orders_raw.csv")
    df["total_price"] = df["total_price"].astype(float)
    df["created_at"] = pd.to_datetime(df["created_at"])
    df.drop_duplicates(subset=["order_id"], inplace=True)
    safe_to_csv(df, "orders_clean.csv")
    logger.info("Transformed orders dataset: %d rows.", len(df))
    return df

if __name__ == "__main__":
    transform_orders()
