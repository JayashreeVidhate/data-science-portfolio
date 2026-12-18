# Databricks notebook — Silver cleansing
from pyspark.sql.functions import col, upper

bronze = spark.read.format("delta").load("/FileStore/tables/bronze/campaigns")
silver = (bronze.dropDuplicates(["campaign_id"])
    .withColumn("channel", upper(col("channel")))
    .filter(col("budget_eur") > 0))

silver.write.format("delta").mode("overwrite").save("/FileStore/tables/silver/campaigns")
print(f"Silver loaded: {silver.count()} rows")
