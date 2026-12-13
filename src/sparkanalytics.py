
import pandas as pd
import numpy as np

print("Loading AirScope dataset...")

df = pd.read_csv(
    "data/processed/airscope_cleaned.csv",
    parse_dates=["date"]
)

print("\nDataset Information:")
print("Total Records:", len(df))
print("Total Cities:", df["city"].nunique())
print("Total Countries:", df["nam_0"].nunique())

print("\n1. Average PM2.5 by Country:")
country_analysis = df.groupby("nam_0")["pm25"].mean().round(2)
print(country_analysis)

print("\n2. Top 10 Cities by Average PM2.5:")
city_analysis = df.groupby("city")["pm25"].mean()
print(city_analysis.sort_values(ascending=False).head(10).round(2))

print("\n3. Monthly Pollution Trend:")
df["month"] = df["date"].dt.to_period("M")
monthly_analysis = df.groupby("month")["pm25"].mean().round(2)
print(monthly_analysis.tail(12))

print("\n4. Overall Pollution Statistics:")
values = df["pm25"].to_numpy()

print("Mean:", round(np.mean(values), 2))
print("Median:", round(np.median(values), 2))
print("Standard Deviation:", round(np.std(values), 2))
print("Maximum:", round(np.max(values), 2))
print("Minimum:", round(np.min(values), 2))

print("\nAirScope Analytics Completed!")
