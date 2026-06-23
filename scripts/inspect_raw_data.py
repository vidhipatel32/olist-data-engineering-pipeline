from pathlib import Path
import pandas as pd

RAW_DATA_PATH = Path("data/raw")

csv_files = list(RAW_DATA_PATH.glob("*.csv"))

print(f"Found {len(csv_files)} CSV files\n")

for file_path in csv_files:
    print("=" * 60)
    print(f"File: {file_path.name}")

    df = pd.read_csv(file_path)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    print("Column names:")
    print(list(df.columns))
    print()