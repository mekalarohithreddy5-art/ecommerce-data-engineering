"""Bronze layer ingestion for the Olist dataset.

Reads the raw CSVs from the landing volume and saves them as Delta tables
in workspace.bronze. Data is kept raw (all strings) with two metadata columns.
"""

RAW_PATH = "/Volumes/workspace/landing/olist_raw"
BRONZE_SCHEMA = "workspace.bronze"

SOURCES = {
    "customers":                    "olist_customers_dataset.csv",
    "geolocation":                  "olist_geolocation_dataset.csv",
    "order_items":                  "olist_order_items_dataset.csv",
    "order_payments":               "olist_order_payments_dataset.csv",
    "order_reviews":                "olist_order_reviews_dataset.csv",
    "orders":                       "olist_orders_dataset.csv",
    "products":                     "olist_products_dataset.csv",
    "sellers":                      "olist_sellers_dataset.csv",
    "product_category_translation": "product_category_name_translation.csv",
}


def load_to_bronze(spark, table_name, file_name,
                   raw_path=RAW_PATH, bronze_schema=BRONZE_SCHEMA):
    """Load one CSV into a Bronze Delta table. Returns the table's row count."""
    from pyspark.sql import functions as F

    df = (
        spark.read
        .option("header", True)
        .option("multiLine", True)
        .option("quote", '"')
        .option("escape", '"')
        .csv(f"{raw_path}/{file_name}")
    )

    df = (
        df
        .withColumn("_ingest_timestamp", F.current_timestamp())
        .withColumn("_source_file", F.lit(file_name))
    )

    (
        df.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(f"{bronze_schema}.{table_name}")
    )

    return spark.table(f"{bronze_schema}.{table_name}").count()


def load_all(spark):
    """Load every source file. Returns {table_name: row_count}."""
    results = {}
    for table_name, file_name in SOURCES.items():
        results[table_name] = load_to_bronze(spark, table_name, file_name)
        print(f"Loaded {table_name}: {results[table_name]} rows")
    return results
