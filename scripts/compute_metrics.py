# scripts/compute_metrics.py
import os
import pandas as pd
from scripts.utils import get_logger, safe_to_csv

logger = get_logger(__name__)

def compute_metrics():
    df = pd.read_csv("orders_clean.csv")

    # Базовые метрики
    aov = float(df["total_price"].mean()) if len(df) else 0.0
    # Repeat Purchase Rate: доля клиентов, у которых >1 заказа
    rpr = float((df.groupby("customer_id")["order_id"].nunique() > 1).mean()) if len(df) else 0.0
    # Простой прокси CLV: средний суммарный чек на клиента (для демо)
    clv = float(df.groupby("customer_id")["total_price"].sum().mean()) if len(df) else 0.0
    total_customers = int(df["customer_id"].nunique())

    metrics = {
        "AOV": round(aov, 2),
        "RPR": round(rpr, 4),
        "CLV": round(clv, 2),
        "Total_Customers": total_customers
    }

    logger.info("Computed metrics: %s", metrics)
    safe_to_csv(pd.DataFrame([metrics]), "out/metrics_summary.csv")
    return metrics

if __name__ == "__main__":
    compute_metrics()
