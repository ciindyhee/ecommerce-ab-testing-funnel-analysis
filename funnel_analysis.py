from google.cloud import bigquery

client = bigquery.Client()

query = """
SELECT column_name, data_type
FROM `bigquery-public-data.thelook_ecommerce.INFORMATION_SCHEMA.COLUMNS`
WHERE table_name = 'events'
"""

df = client.query(query).to_dataframe()
print(df)