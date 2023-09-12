from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scripts.extract_shopify_orders import extract_orders
from scripts.transform_orders import transform_orders
from scripts.load_to_snowflake import load_orders
from scripts.compute_metrics import compute_metrics

default_args = {
    "owner": "data_team",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="retail_orders_dag",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=datetime(2023, 4, 1),
    catchup=False,
    tags=["retail", "orders"],
) as dag:

    extract = PythonOperator(
        task_id="extract_orders",
        python_callable=extract_orders,
    )

    transform = PythonOperator(
        task_id="transform_orders",
        python_callable=transform_orders,
    )

    load = PythonOperator(
        task_id="load_orders",
        python_callable=load_orders,
    )

    metrics = PythonOperator(
        task_id="compute_metrics",
        python_callable=compute_metrics,
    )

    extract >> transform >> load >> metrics
