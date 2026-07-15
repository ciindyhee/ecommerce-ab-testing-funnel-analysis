import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

df = pd.read_csv("traffic_conversion_rates.csv")

group_a = df[df["traffic_source"] == "Email"].iloc[0]
group_b = df[df["traffic_source"] == "YouTube"].iloc[0]

a_conversions = int(group_a["purchase"])
a_total = int(group_a["product"])

b_conversions = int(group_b["purchase"])
b_total = int(group_b["product"])

count = [a_conversions, b_conversions]
nobs = [a_total, b_total]

z_stat, p_value = proportions_ztest(count, nobs)

email_rate = a_conversions / a_total
youtube_rate = b_conversions / b_total
lift = (email_rate - youtube_rate) / youtube_rate

print("Simulated A/B Test: Email vs YouTube")
print("------------------------------------")
print(f"Group A - Email: {a_conversions:,} purchases / {a_total:,} product sessions")
print(f"Group B - YouTube: {b_conversions:,} purchases / {b_total:,} product sessions")
print(f"Email conversion rate: {email_rate:.4%}")
print(f"YouTube conversion rate: {youtube_rate:.4%}")
print(f"Relative lift: {lift:.2%}")
print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value: {p_value:.4f}")

if p_value < 0.05:
    print("Result: Statistically significant difference at the 95% confidence level.")
else:
    print("Result: No statistically significant difference at the 95% confidence level.")