from google.cloud import bigquery
import pandas as pd

client = bigquery.Client()

query = """
SELECT
  p.category,
  COUNT(DISTINCT oi.order_id) AS total_orders,
  COUNT(oi.id) AS total_items_sold,
  ROUND(SUM(oi.sale_price), 2) AS total_revenue,
  ROUND(AVG(oi.sale_price), 2) AS avg_item_price,
  ROUND(SUM(oi.sale_price) / COUNT(DISTINCT oi.order_id), 2) AS aov
FROM
  `bigquery-public-data.thelook_ecommerce.order_items` oi
JOIN
  `bigquery-public-data.thelook_ecommerce.products` p
ON
  oi.product_id = p.id
WHERE
  oi.status = 'Complete'
GROUP BY
  p.category
HAVING
  total_orders >= 100
ORDER BY
  aov DESC
"""

df = client.query(query).to_dataframe()

pd.set_option("display.max_columns", None)
print(df)

df.to_csv("category_aov_analysis.csv", index=False)