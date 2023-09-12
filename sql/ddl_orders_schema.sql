CREATE TABLE IF NOT EXISTS ORDERS (
  order_id STRING,
  customer_id STRING,
  total_price NUMBER(10,2),
  created_at TIMESTAMP_NTZ
);

CREATE TABLE IF NOT EXISTS CUSTOMERS (
  customer_id STRING,
  name STRING,
  email STRING
);

CREATE TABLE IF NOT EXISTS TRANSACTIONS (
  transaction_id STRING,
  order_id STRING,
  amount NUMBER(10,2),
  status STRING
);

