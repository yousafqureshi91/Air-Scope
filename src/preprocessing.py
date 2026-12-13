
import pandas as pd
from pathlib import Path

files = list(Path("data/raw").rglob("*.csv"))
input_file = files[0]

output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "airscope_cleaned.csv"

first_chunk = True
total_rows = 0

for chunk in pd.read_csv(input_file, chunksize=500000):

    chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")

    chunk = chunk.dropna(subset=["date", "pm25", "city"])

    chunk = chunk.drop_duplicates()

    chunk = chunk[chunk["pm25"] >= 0]

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    total_rows += len(chunk)
    first_chunk = False

    print("Processed records:", total_rows)

print("\nPreprocessing completed!")
print("Cleaned dataset:", output_file)
print("Total cleaned records:", total_rows)
