from pathlib import Path
import pandas as pd

RAW_DATA_PATH = Path("data/raw")

csv_files = list(RAW_DATA_PATH.glob("*.csv"))

print(f"Checking data quality for {len(csv_files)} CSV files\n")

for file_path in csv_files:
    print("=" * 70)
    print(f"File: {file_path.name}")

    df = pd.read_csv(file_path)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    duplicate_count = df.duplicated().sum()
    print(f"Duplicate rows: {duplicate_count}")

    print("\nMissing values:")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0])

    print("\nData types:")
    print(df.dtypes)

    print()