# E-Commerce Data Engineering Pipeline

End-to-end pipeline using PySpark, Databricks and Delta Lake on the Olist Brazilian E-Commerce dataset, following the Medallion Architecture (Bronze, Silver, Gold).

## Status

Work in progress.

## Project Structure

```text
ecommerce-data-engineering/
├── data/                  # Raw and sample datasets (raw CSVs ignored by Git)
│   ├── raw/
│   └── sample/
├── notebooks/             # Databricks notebooks for Bronze, Silver, and Gold layers
│   ├── 01_bronze_ingestion.py
│   ├── 02_silver_transformation.py
│   └── 03_gold_analytics.py
├── src/                   # Reusable Python modules for the pipeline
│   ├── __init__.py
│   ├── ingestion/
│   ├── transformations/
│   ├── quality/
│   └── utils/
├── tests/                 # Automated unit and data quality tests
├── docs/                  # Project documentation and architecture notes
├── README.md
├── requirements.txt
└── .gitignore
```
