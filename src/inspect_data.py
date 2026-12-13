
import pandas as pd
from pathlib import Path

files = list(Path("data/raw").rglob("*.csv"))
file = files[0]

cities = set()
countries = set()

min_date = None
max_date = None
min_pm25 = float("inf")
max_pm25 = float("-inf")

invalid_pm25 = 0
total_rows = 0

for chunk in pd.read_csv(file, chunksize=500000):

    chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")

    total_rows += len(chunk)

    cities.update(chunk["city"].dropna().unique())
    countries.update(chunk["nam_0"].dropna().unique())

    min_date = min(min_date, chunk["date"].min()) if min_date else chunk["date"].min()
    max_date = max(max_date, chunk["date"].max()) if max_date else chunk["date"].max()

    min_pm25 = min(min_pm25, chunk["pm25"].min())
    max_pm25 = max(max_pm25, chunk["pm25"].max())

    invalid_pm25 += (chunk["pm25"] < 0).sum()

print("Total Records:", total_rows)
print("Total Cities:", len(cities))
print("Countries:", sorted(countries))
print("First Date:", min_date)
print("Last Date:", max_date)
print("Minimum PM2.5:", min_pm25)
print("Maximum PM2.5:", max_pm25)
print("Invalid PM2.5 Records:", invalid_pm25)
