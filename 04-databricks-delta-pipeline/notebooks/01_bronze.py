# Databricks notebook — Bronze ingestion
from pyspark.sql.functions import current_timestamp, lit

df = (spark.read.option("header", True).option("inferSchema", True)
      .csv("/FileStore/tables/campaigns.csv")
      .withColumn("ingested_at", current_timestamp())
      .withColumn("source", lit("csv")))

df.write.format("delta").mode("overwrite").save("/FileStore/tables/bronze/campaigns")
print(f"Bronze loaded: {df.count()} rows")
