
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("AirScope") \
    .master("local[2]") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .getOrCreate()

print("Apache Spark is working!")

data = [
    ("Islamabad", 45.5),
    ("Delhi", 120.3),
    ("Dhaka", 85.2),
    ("Kathmandu", 32.4)
]

df = spark.createDataFrame(data, ["city", "pm25"])
df.show()

spark.stop()
