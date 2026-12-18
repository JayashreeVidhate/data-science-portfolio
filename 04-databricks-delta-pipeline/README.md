# Databricks + Delta Lake Analytics Pipeline

Medallion-architecture pipeline (Bronze / Silver / Gold) on Databricks Community Edition feeding clean datasets for ML and BI consumption.

## Architecture
```
Raw CSV → Bronze (raw + audit) → Silver (cleansed) → Gold (aggregated) → ML / BI
```

## Tech Stack
- Azure Databricks Community Edition (free)
- PySpark + Spark SQL
- Delta Lake (ACID, schema evolution, time travel)

## How to Run
1. Sign up for Databricks Community Edition: https://community.cloud.databricks.com
2. Upload CSVs from `/data/` to DBFS `/FileStore/tables/`
3. Import notebooks from `/notebooks/`
4. Run in order: 01 → 02 → 03
