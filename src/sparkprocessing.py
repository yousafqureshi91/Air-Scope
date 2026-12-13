
import csv
from pathlib import Path
import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, count, avg, min, max, round
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, LongType

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = SparkSession.builder \
    .appName("AirScope Data Processing") \
    .master("local[2]") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .config("spark.sql.shuffle.partitions", "4") \
    .getOrCreate()

schema = StructType([
    StructField("wb_region", StringType(), True),
    StructField("nam_0", StringType(), True),
    StructField("adm0_wb_a3", StringType(), True),
    StructField("pm25_iso3", StringType(), True),
    StructField("adm1cd_c", StringType(), True),
    StructField("geonameid", LongType(), True),
    StructField("city", StringType(), True),
    StructField("latitude", DoubleType(), True),
    StructField("longitude", DoubleType(), True),
    StructField("population", LongType(), True),
    StructField("date", StringType(), True),
    StructField("pm25", DoubleType(), True)
])

print("Loading AirScope dataset...")

df = spark.read \
    .option("header", True) \
    .schema(schema) \
    .csv("data/processed/airscope_cleaned.csv")

df = df.withColumn("date", to_date(col("date")))

print("\nDataset Structure:")
df.printSchema()

print("\nTotal Records:", df.count())

print("\nAverage PM2.5 by Country:")

summary = df.groupBy("nam_0").agg(
    count("*").alias("total_records"),
    round(avg("pm25"), 2).alias("average_pm25"),
    round(min("pm25"), 2).alias("minimum_pm25"),
    round(max("pm25"), 2).alias("maximum_pm25")
).orderBy(col("average_pm25").desc())

summary.show()

output_file = Path("data/processed/spark_country_summary.csv")

rows = summary.collect()

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Country", "Total Records", "Average PM2.5", "Minimum PM2.5", "Maximum PM2.5"])

    for row in rows:
        writer.writerow(row)

print("\nSpark processing completed!")
print("Country summary saved:", output_file)

spark.stop()

print("\nSpark processing completed!")
print("Country summary saved in data/processed/spark_country_summary")

spark.stop()

