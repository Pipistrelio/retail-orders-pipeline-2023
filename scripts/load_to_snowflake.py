import os, pandas as pd
from scripts.utils import get_logger, safe_to_csv
logger = get_logger(__name__)

def load_orders():
    df = pd.read_csv("orders_clean.csv")
    safe_to_csv(df, "out/orders_loaded.csv")  # офлайн-режим
    logger.info("Loaded %d orders (offline mode).", len(df))

if __name__ == "__main__":
    load_orders()
