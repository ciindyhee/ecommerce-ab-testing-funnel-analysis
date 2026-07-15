import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("category_aov_analysis.csv")

top10 = df.sort_values("total_revenue", ascending=False).head(10)

plt.figure(figsize=(11, 6))
bars = plt.barh(top10["category"], top10["total_revenue"])

plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.title("Top 10 Product Categories by Total Revenue")
plt.gca().invert_yaxis()

for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 5000,
        bar.get_y() + bar.get_height() / 2,
        f"${width:,.0f}",
        va="center"
    )

plt.tight_layout()
plt.savefig("top_10_categories_by_revenue.png", dpi=300, bbox_inches="tight")
plt.show()