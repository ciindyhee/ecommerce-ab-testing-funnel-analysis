import pandas as pd

df = pd.read_csv("funnel_by_browser.csv")

pivot = df.pivot(
    index="browser",
    columns="event_type",
    values="unique_sessions"
).reset_index()

pivot["product_to_cart_rate"] = pivot["cart"] / pivot["product"]
pivot["cart_to_purchase_rate"] = pivot["purchase"] / pivot["cart"]
pivot["product_to_purchase_rate"] = pivot["purchase"] / pivot["product"]

print(pivot)

pivot.to_csv("browser_conversion_rates.csv", index=False)