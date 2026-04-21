import pandas as pd
import numpy as np
import sqlite3

# -----------------------------
# 1. Dates generate
# -----------------------------
dates = pd.date_range("2024-01-01", periods=30)

# -----------------------------
# 2. Campaigns data
# -----------------------------
campaigns = pd.DataFrame({
    "campaign_id": [1, 2, 3],
    "campaign_name": ["Google Ads", "Instagram Ads", "YouTube Ads"],
    "channel": ["Google", "Meta", "YouTube"]
})

# -----------------------------
# 3. Ad Spend data
# -----------------------------
ad_spend = pd.DataFrame({
    "date": np.random.choice(dates, 100),
    "campaign_id": np.random.randint(1, 4, 100),
    "spend": np.random.randint(100, 1000, 100)
})

# -----------------------------
# 4. Clicks data
# -----------------------------
clicks = pd.DataFrame({
    "date": np.random.choice(dates, 100),
    "campaign_id": np.random.randint(1, 4, 100),
    "clicks": np.random.randint(10, 200, 100)
})

# -----------------------------
# 5. Conversions data
# -----------------------------
conversions = pd.DataFrame({
    "date": np.random.choice(dates, 100),
    "campaign_id": np.random.randint(1, 4, 100),
    "conversions": np.random.randint(1, 50, 100),
    "revenue": np.random.randint(500, 5000, 100)
})

# -----------------------------
# 6. Save CSV files
# -----------------------------
campaigns.to_csv("campaigns.csv", index=False)
ad_spend.to_csv("ad_spend.csv", index=False)
clicks.to_csv("clicks.csv", index=False)
conversions.to_csv("conversions.csv", index=False)

print("CSV files created successfully!")

# -----------------------------
# 7. SQLite database setup
# -----------------------------
conn = sqlite3.connect("marketing.db")

# Load data into SQL tables
campaigns.to_sql("campaigns", conn, if_exists="replace", index=False)
ad_spend.to_sql("ad_spend", conn, if_exists="replace", index=False)
clicks.to_sql("clicks", conn, if_exists="replace", index=False)
conversions.to_sql("conversions", conn, if_exists="replace", index=False)

print("Data loaded into SQL database!")

# -----------------------------
# 8. First SQL query (test)
# -----------------------------
query = """
SELECT campaign_id, SUM(spend) as total_spend
FROM ad_spend
GROUP BY campaign_id
"""

result = pd.read_sql(query, conn)
print("\nSQL Output:")
print(result)

# -----------------------------
# 9. ROI Calculation Query
# -----------------------------
roi_query = """
SELECT 
    a.campaign_id,
    SUM(c.revenue) AS total_revenue,
    SUM(a.spend) AS total_spend,
    (SUM(c.revenue) - SUM(a.spend)) * 1.0 / SUM(a.spend) * 100 AS ROI
FROM ad_spend a
JOIN conversions c
ON a.campaign_id = c.campaign_id
GROUP BY a.campaign_id
ORDER BY ROI DESC;
"""

roi_result = pd.read_sql(roi_query, conn)
print("\nROI Output:")
print(roi_result)




