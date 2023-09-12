# retail-orders-pipeline-2023

Lightweight ETL pipeline for a Canadian apparel e-commerce client (synthetic demo).
Daily ingestion of orders, cleaning/normalization, offline “loader”, and basic KPIs.

## Stack
- Python 3.10 (compatible 3.8+)
- pandas 1.5
- Airflow 2.5 (optional, for DAG runs)
- Snowflake connector (not required in offline mode)

## Structure
retail-orders-pipeline-2023/
├─ dags/
│  └─ retail_orders_dag.py
├─ scripts/
│  ├─ extract_shopify_orders.py
│  ├─ transform_orders.py
│  ├─ load_to_snowflake.py
│  ├─ compute_metrics.py
│  └─ utils.py
├─ sql/
│  ├─ ddl_orders_schema.sql
│  ├─ aggregate_metrics.sql
│  └─ quality_checks.sql
├─ sample_data/
│  ├─ orders.json
│  ├─ customers.json
│  └─ transactions.json
├─ requirements.txt
├─ .gitignore
├─ CHANGELOG.md
└─ README.md

## Usage (offline)
```bash
python scripts/extract_shopify_orders.py
python scripts/transform_orders.py
python scripts/load_to_snowflake.py
python scripts/compute_metrics.py
