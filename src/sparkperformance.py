
import os
import sys
import time
import pandas as pd
from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, round as spark_round

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

file_path = "data/processed/airscope_cleaned.csv"

print("Starting Pandas performance test...")

start = time.time()

pandas_df = pd.read_csv(file_path)
pandas_result = pandas_df.groupby("nam_0")["pm25"].mean()

pandas_time = time.time() - start

print("\nPandas Results:")
print(pandas_result.round(2))
print("Pandas Execution Time:", round(pandas_time, 2), "seconds")

del pandas_df

print("\nStarting Spark performance test...")

spark = SparkSession.builder \
    .appName("AirScope Performance") \
    .master("local[2]") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .config("spark.sql.shuffle.partitions", "4") \
    .getOrCreate()

start = time.time()

spark_df = spark.read.option("header", True).csv(file_path)

spark_result = spark_df.groupBy("nam_0").agg(
    spark_round(avg(spark_df["pm25"].cast("double")), 2).alias("average_pm25")
)

spark_result.show()

spark_time = time.time() - start

print("Spark Execution Time:", round(spark_time, 2), "seconds")

print("\nPerformance Comparison:")
print("Pandas:", round(pandas_time, 2), "seconds")
print("Spark:", round(spark_time, 2), "seconds")

spark.stop()
