import os
import pandas as pd

def check_file_exists(**kwargs):
    file_path = "/opt/airflow/data/raw/stock_prices.csv"

    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"❌ File not found: {file_path}")

    df = pd.read_csv(file_path)

    print("📊 Columns in CSV:", list(df.columns))
    print("🔍 First rows:\n", df.head())

    required_cols = ["date", "close"]   # 👈 ใช้ date+close ตามไฟล์จริง
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"❌ Missing required column: {col}")

    if df["date"].isnull().any() or df["close"].isnull().any():
        raise ValueError("❌ Null values found in 'date' or 'close' columns")

    print("✅ File validation passed!")
