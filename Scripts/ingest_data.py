import pandas as pd
import os

RAW_DIR = "data/raw/"

def load_raw_data():
    files = [f for f in os.listdir(RAW_DIR) if f.endswith(".csv")]

    raw_dataframes = {}
    for file in files:
        path = os.path.join(RAW_DIR, file)
        print(f"Reading file: {path}")  # <-- debug line
        df = pd.read_csv(path)
        raw_dataframes[file] = df
        print(f"\nLoaded {file} with {len(df)} rows and {len(df.columns)} columns")
        print(df.head())  # print first 5 rows

    return raw_dataframes

def main():
    print("Ingesting Ashes dataset...")
    raw_data = load_raw_data()
    print("Ingestion complete.")

if __name__ == "__main__":
    main()



