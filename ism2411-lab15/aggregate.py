#SQ1: Yeah mostly, titles and axis labels help—maybe fix any crowded/rotated labels or pick clearer chart types if needed.
#SQ2: South made $605,454.95 (29.0% above the $468,757.99 regional average); Month 12 hit $199,684.11 (26.5% above the monthly average); order size is right-skewed with a $144.99 median and $409.32 mean
#SQ3: Setting up the env/packages, closing pop-up chart windows one by one, and remembering savefig before show.
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
if "revenue" not in df.columns:
  df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Exercise 1 (Q1): Revenue by region
by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#3b82f6")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()
print(
    f"Top region: {by_region.iloc[0]['region']} "
    f"(${by_region.iloc[0]['revenue']:,.2f})"
)
# The South region generates the highest total revenue at $605,454.95.
# Exercise 2 (Q2): Monthly revenue trend
monthly = df.groupby("month")["revenue"].sum().reset_index()
avg_rev = monthly["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct_above = ((peak["revenue"] - avg_rev) / avg_rev) * 100

plt.figure(figsize=(10, 5))
plt.plot(
    monthly["month"],
    monthly["revenue"],
    marker="o",
    linewidth=2,
    color="#10b981",
)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()
print(
    f"Peak month: {int(peak['month'])} (${peak['revenue']:,.2f}, "
    f"{pct_above:.1f}% above monthly average)"
)
# Revenue peaks in month 12 (December) at $199,684.11, which is 26.5% above the monthly average.
# Exercise 3 (Q3): Order size distribution
median_rev = df["revenue"].median()
mean_rev = df["revenue"].mean()

plt.figure(figsize=(8, 5))
plt.hist(
    df["revenue"], bins=20, color="#6366f1", edgecolor="black", alpha=0.85
)
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()
print(f"Median: ${median_rev:,.2f} | Mean: ${mean_rev:,.2f}")
# Because the order revenue distribution is right-skewed, high-value orders pull the mean up, making the median a better measure of a typical order while the mean reflects overall/high-end revenue impact.
# Exercise 4 (Q4): Custom business question
# Chart choice: Bar chart compares discrete categories clearly.
category_col = (
    "product_category" if "product_category" in df.columns else "category"
)
by_cat = (
    df.groupby(category_col)["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(10, 5))
plt.bar(by_cat[category_col], by_cat["revenue"], color="#f59e0b")
plt.title("Total Revenue by Category", fontsize=14, fontweight="bold")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()

# Exercise 5: Seaborn version
# Observation: Seaborn provides cleaner default styling and DataFrame-native syntax.
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#0284c7")
plt.title("Total Revenue by Region (Seaborn)", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q5_seaborn.png", dpi=150, bbox_inches="tight")
plt.show()

# Exercise 6: Multiple aggregations with .agg()
id_col = "order_id" if "order_id" in df.columns else df.columns[0]
summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=(id_col, "count"),
)
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)
# South has the most orders (1,465), while North has the highest average order value.