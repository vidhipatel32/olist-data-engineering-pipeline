import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, inspect, text

RAW_DATA_PATH = Path("data/raw")
SCHEMA_NAME = "raw"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://olist_user:olist_password@localhost:5432/olist_db",
)

engine = create_engine(DATABASE_URL)

csv_files = sorted(RAW_DATA_PATH.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/raw")

# Create the raw schema if it does not exist.
with engine.begin() as connection:
    connection.execute(
        text(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA_NAME};")
    )

print(f"Found {len(csv_files)} CSV files")
print(f"Loading files into PostgreSQL schema: {SCHEMA_NAME}\n")

for csv_file in csv_files:
    table_name = csv_file.stem

    print("=" * 70)
    print(f"Reading file: {csv_file.name}")

    df = pd.read_csv(csv_file, low_memory=False)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    print(f"Loading into table: {SCHEMA_NAME}.{table_name}")

    with engine.begin() as connection:
        table_exists = inspect(connection).has_table(
            table_name,
            schema=SCHEMA_NAME,
        )

        if table_exists:
            print(
                f"Clearing existing table: "
                f"{SCHEMA_NAME}.{table_name}"
            )

            connection.execute(
                text(
                    f'TRUNCATE TABLE '
                    f'"{SCHEMA_NAME}"."{table_name}"'
                )
            )

        df.to_sql(
            name=table_name,
            con=connection,
            schema=SCHEMA_NAME,
            if_exists="append",
            index=False,
            chunksize=5000,
            method="multi",
        )

    print(f"Loaded successfully: {SCHEMA_NAME}.{table_name}\n")

print("All CSV files loaded into PostgreSQL successfully.")