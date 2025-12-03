#PySpark placeholder script
from pyspark.sql import SparkSession
spark=spark.read.csv("data/insurance.csv", header=True, inferSchema=True)
df.printSchema()
result=df.groupBy().sum()
result.show()
spark.stop()
