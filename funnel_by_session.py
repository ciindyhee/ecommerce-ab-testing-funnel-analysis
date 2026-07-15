from google.cloud import bigquery
import pandas as pd

client = bigquery.Client()

query = """
SELECT
  traffic_source,
  event_type,
  COUNT(DISTINCT session_id) AS unique_sessions
FROM
  `bigquery-public-data.thelook_ecommerce.events`
WHERE
  event_type IN ('product', 'cart', 'purchase')
GROUP BY
  traffic_source, event_type
ORDER BY
  traffic_source,
  CASE event_type
    WHEN 'product' THEN 1
    WHEN 'cart' THEN 2
    WHEN 'purchase' THEN 3
  END
"""

df = client.query(query).to_dataframe()
print(df)
df.to_csv("funnel_by_session.csv", index=False)