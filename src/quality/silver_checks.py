"""Quality checks for the Silver layer."""

SILVER_SCHEMA = "workspace.silver"

KEYS = {
    "customers":      ["customer_id"],
    "sellers":        ["seller_id"],
    "geolocation":    ["geolocation_zip_code_prefix"],
    "products":       ["product_id"],
    "orders":         ["order_id"],
    "order_items":    ["order_id", "order_item_id"],
    "order_payments": ["order_id", "payment_sequential"],
    "order_reviews":  ["review_id", "order_id"],
}


def check_keys(spark):
    for table, keys in KEYS.items():
        df = spark.table(f"{SILVER_SCHEMA}.{table}")
        total = df.count()
        distinct = df.select(*keys).distinct().count()
        nulls = df.filter(" OR ".join(f"{k} IS NULL" for k in keys)).count()
        assert total == distinct and nulls == 0, f"Key problem in {table}"
        print(f"{table}: OK ({total} rows)")


def orphans(spark, child, child_key, parent, parent_key):
    c = spark.table(f"{SILVER_SCHEMA}.{child}")
    p = spark.table(f"{SILVER_SCHEMA}.{parent}")
    return c.join(p, c[child_key] == p[parent_key], "left_anti").count()
