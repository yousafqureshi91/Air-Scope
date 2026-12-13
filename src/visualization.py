
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv(
    "data/processed/airscope_cleaned.csv",
    parse_dates=["date"]
)

output = Path("reports/visualizations")
output.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(10, 6))
df.groupby("nam_0")["pm25"].mean().sort_values().plot(
    kind="bar", title="Average PM2.5 by Country"
)
plt.ylabel("Average PM2.5")
plt.xlabel("Country")
plt.tight_layout()
plt.savefig(output / "country_comparison.png")
plt.close()

df["month"] = df["date"].dt.to_period("M")
monthly = df.groupby("month")["pm25"].mean()

plt.figure(figsize=(12, 6))
monthly.plot(kind="line", title="Monthly Air Pollution Trend")
plt.ylabel("Average PM2.5")
plt.xlabel("Month")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output / "monthly_trend.png")
plt.close()

cities = df.groupby(["nam_0", "city"])["pm25"].mean()
top_cities = cities.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
top_cities.sort_values().plot(kind="barh", title="Top 10 Cities by Average PM2.5")
plt.xlabel("Average PM2.5")
plt.ylabel("City and Country")
plt.tight_layout()
plt.savefig(output / "top_cities.png")
plt.close()

plt.figure(figsize=(10, 6))
plt.hist(df["pm25"], bins=50)
plt.title("Distribution of PM2.5 Levels")
plt.xlabel("PM2.5")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(output / "pollution_distribution.png")
plt.close()

print("All four visualizations created successfully!")
print("Saved in:", output)
