import os

from sqlalchemy import create_engine, text


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://olist_user:olist_password@localhost:5432/olist_db",
)

engine = create_engine(DATABASE_URL)

queries = {
    "raw_orders": (
        "SELECT COUNT(*) FROM raw.olist_orders_dataset"
    ),
    "staging_orders": (
        "SELECT COUNT(*) FROM staging.stg_orders"
    ),
    "customer_summary": (
        "SELECT COUNT(*) FROM marts.customer_order_summary"
    ),
    "sales_categories": (
        "SELECT COUNT(*) FROM marts.sales_by_category"
    ),
    "seller_performance": (
        "SELECT COUNT(*) FROM marts.seller_performance"
    ),
}
with engine.connect() as connection:
    results = {
        name: connection.execute(text(query)).scalar_one()
        for name, query in queries.items()
    }

print("Pipeline validation results:")

for name, count in results.items():
    print(f"{name}: {count} rows")

if results["raw_orders"] != results["staging_orders"]:
    raise ValueError(
        "Validation failed: raw and staging order counts do not match."
    )

for table_name in (
    "customer_summary",
    "sales_categories",
    "seller_performance",
):
    if results[table_name] == 0:
        raise ValueError(
            f"Validation failed: {table_name} is empty."
        )

print("All pipeline validation checks passed.")