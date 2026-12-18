# Databricks notebook — Gold aggregates
from pyspark.sql.functions import sum as _sum, avg

silver = spark.read.format("delta").load("/FileStore/tables/silver/campaigns")
gold = (silver.groupBy("channel", "audience_segment")
    .agg(_sum("revenue_eur").alias("total_revenue"),
         avg("revenue_eur").alias("avg_revenue"),
         _sum("budget_eur").alias("total_budget")))

gold.write.format("delta").mode("overwrite").save("/FileStore/tables/gold/channel_performance")
print(f"Gold loaded: {gold.count()} rows")
