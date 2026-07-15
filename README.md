# Ecommerce Funnel and Product Category Analysis

This project analyzes ecommerce user behavior and product performance using the public `thelook_ecommerce` dataset in Google BigQuery. The goal is to evaluate conversion behavior across marketing channels and browsers, then identify product categories that drive higher average order value and revenue.

## Tools Used

- Python
- Google BigQuery
- pandas
- matplotlib
- SQL

## Analysis Steps

1. Queried event-level ecommerce data from BigQuery.
2. Built funnel tables for product view, cart, and purchase events.
3. Compared conversion rates by traffic source and browser.
4. Joined order item and product tables to analyze category-level revenue and average order value.
5. Created visualizations for top categories by AOV and total revenue.

## Key Findings

Traffic-source conversion rates were highly consistent. Product-to-purchase conversion ranged from about 26.39% to 26.69%, suggesting traffic source was not a strong driver of conversion differences in this dataset.

Browser conversion rates were also highly consistent. Product-to-purchase conversion stayed around 26.5% to 26.8% across browsers, suggesting browser type was not a meaningful segmentation variable.

Outerwear & Coats was the strongest product category, ranking first in both total revenue and average order value. It generated about $336K in completed-order revenue with an AOV of about $151.

Jeans had lower AOV than premium categories such as Suits & Sport Coats, but its high order volume made it the second-highest revenue category. This shows the importance of analyzing both customer value and volume.

Lower-AOV categories such as Socks, Socks & Hosiery, and Underwear may be better suited for bundling, add-on offers, or cross-sell strategies rather than primary acquisition campaigns.

## Business Recommendations

Prioritize high-AOV categories such as Outerwear & Coats and Suits & Sport Coats in paid acquisition and promotional campaigns.

Use high-volume categories such as Jeans to support broad merchandising and retention campaigns.

Use lower-AOV categories as add-ons or bundle products to increase cart size.

Avoid over-segmenting campaigns by browser or traffic source unless future data shows larger behavioral differences.