"""
Coffee Shop Sales Analysis
---------------------------
Reads, cleans, analyses and writes results directly into dashboard.html
so the dashboard works by simply double-clicking the file — no server needed.
"""

import pandas as pd
import json
from datetime import datetime

# ─────────────────────────────────────────────
# 1. READ
# ─────────────────────────────────────────────
print("Reading dataset...")
df = pd.read_csv("index_1 (1).csv")
print(f"  Rows loaded : {len(df)}")
print(f"  Columns     : {list(df.columns)}")

# ─────────────────────────────────────────────
# 2. CLEAN
# ─────────────────────────────────────────────
print("\nCleaning data...")

df["date"]     = pd.to_datetime(df["date"])
df["datetime"] = pd.to_datetime(df["datetime"])

df["year"]       = df["date"].dt.year
df["month"]      = df["date"].dt.month
df["month_name"] = df["date"].dt.strftime("%b %Y")
df["day_name"]   = df["date"].dt.day_name()
df["hour"]       = df["datetime"].dt.hour

df["cash_type"] = df["cash_type"].str.strip().str.lower()
df["card"]      = df["card"].fillna("CASH")

before = len(df)
df = df.dropna(subset=["money", "coffee_name"])
print(f"  Rows removed (missing money/coffee): {before - len(df)}")

before = len(df)
df = df.drop_duplicates()
print(f"  Duplicate rows removed : {before - len(df)}")
print(f"  Clean rows remaining   : {len(df)}")

# ─────────────────────────────────────────────
# 3. STATISTICS
# ─────────────────────────────────────────────
print("\nCalculating statistics...")

total_revenue    = round(df["money"].sum(), 2)
total_orders     = len(df)
avg_order_value  = round(df["money"].mean(), 2)
unique_customers = df[df["cash_type"] == "card"]["card"].nunique()
date_range_start = df["date"].min().strftime("%d %b %Y")
date_range_end   = df["date"].max().strftime("%d %b %Y")

print(f"  Total Revenue     : {total_revenue}")
print(f"  Total Orders      : {total_orders}")
print(f"  Avg Order Value   : {avg_order_value}")
print(f"  Unique Card Users : {unique_customers}")

# ─────────────────────────────────────────────
# 4. AGGREGATIONS
# ─────────────────────────────────────────────
coffee_orders  = df.groupby("coffee_name").size().sort_values(ascending=False).reset_index()
coffee_orders.columns = ["coffee", "orders"]

coffee_revenue = df.groupby("coffee_name")["money"].sum().round(2).sort_values(ascending=False).reset_index()
coffee_revenue.columns = ["coffee", "revenue"]

monthly = (
    df.groupby(["year", "month", "month_name"])["money"]
    .sum().reset_index().sort_values(["year", "month"])
)
monthly["revenue"] = monthly["money"].round(2)

payment = df.groupby("cash_type").agg(count=("money","count"), revenue=("money","sum")).round(2).reset_index()
payment.columns = ["method", "count", "revenue"]

hourly = df.groupby("hour").size().reset_index()
hourly.columns = ["hour", "orders"]
hourly["hour_label"] = hourly["hour"].apply(lambda h: f"{h:02d}:00")

day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
daily = df.groupby("day_name").agg(orders=("money","count"), revenue=("money","sum")).reindex(day_order).round(2).reset_index()
daily.columns = ["day", "orders", "revenue"]

card_df = df[df["cash_type"] == "card"]
top_customers = (
    card_df.groupby("card")
    .agg(visits=("money","count"), total_spent=("money","sum"))
    .sort_values("visits", ascending=False)
    .head(10).round(2).reset_index()
)
top_customers.columns = ["card_id", "visits", "total_spent"]

# ─────────────────────────────────────────────
# 5. ASSEMBLE DATA
# ─────────────────────────────────────────────
results = {
    "meta": {
        "date_range_start": date_range_start,
        "date_range_end":   date_range_end,
        "generated_at":     datetime.now().strftime("%d %b %Y %H:%M")
    },
    "summary": {
        "total_revenue":    total_revenue,
        "total_orders":     total_orders,
        "avg_order_value":  avg_order_value,
        "unique_customers": unique_customers
    },
    "coffee_orders":  coffee_orders.to_dict(orient="records"),
    "coffee_revenue": coffee_revenue.to_dict(orient="records"),
    "monthly_trend":  monthly[["month_name", "revenue"]].to_dict(orient="records"),
    "payment":        payment.to_dict(orient="records"),
    "hourly":         hourly[["hour_label", "orders"]].to_dict(orient="records"),
    "daily":          daily.to_dict(orient="records"),
    "top_customers":  top_customers.to_dict(orient="records"),
}

# Also save results.json as a backup
with open("results.json", "w") as f:
    json.dump(results, f, indent=2)
print("\n  results.json saved.")

# ─────────────────────────────────────────────
# 6. INJECT DATA INTO dashboard.html
# ─────────────────────────────────────────────
print("  Injecting data into dashboard.html...")

with open("dashboard.html", "r", encoding="utf-8") as f:
    html = f.read()

data_block = f"const DATA = {json.dumps(results, indent=2)};"

# Replace everything between the DATA injection markers
import re
html = re.sub(
    r"// %%DATA_START%%.*?// %%DATA_END%%",
    f"// %%DATA_START%%\n{data_block}\n// %%DATA_END%%",
    html,
    flags=re.DOTALL
)

with open("dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)

print("  dashboard.html updated.")
print("\n✅ Done! Double-click dashboard.html to view your results.")
