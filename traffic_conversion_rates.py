import pandas as pd

df = pd.read_csv("funnel_by_session.csv")

pivot = df.pivot(
    index="traffic_source",
    columns="event_type",
    values="unique_sessions"
).reset_index()

pivot["product_to_cart_rate"] = pivot["cart"] / pivot["product"]
pivot["cart_to_purchase_rate"] = pivot["purchase"] / pivot["cart"]
pivot["product_to_purchase_rate"] = pivot["purchase"] / pivot["product"]

pivot = pivot.sort_values("product_to_purchase_rate", ascending=False)

pd.set_option("display.max_columns", None)
print(pivot)

pivot.to_csv("traffic_conversion_rates.csv", index=False)