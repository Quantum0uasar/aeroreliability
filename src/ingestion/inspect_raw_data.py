import os
import glob
import pandas as pd

def load_and_inspect():
    # 1. Define the path to your raw data
    path = os.path.join("data", "raw", "faa_sdr")
    all_files = glob.glob(os.path.join(path, "*.csv"))
    
    if not all_files:
        print("Error: No CSV files found. Check your folder path.")
        return

    print(f"Found {len(all_files)} files. Combining them now...")

    # 2. Combine all CSVs into one DataFrame
    # We use low_memory=False because the FAA data will likely have mixed data types in columns
    df_list = []
    for file in all_files:
        df = pd.read_csv(file, low_memory=False)
        df_list.append(df)

    combined_df = pd.concat(df_list, ignore_index=True)

    # 3. Inspect the data
    print("\n--- DATA OVERVIEW ---")
    print(f"Total Reports (Rows): {combined_df.shape[0]:,}")
    print(f"Total Attributes (Columns): {combined_df.shape[1]}")

    print("\n--- AVAILABLE COLUMNS ---")
    # Printing columns sorted alphabetically makes it easier to scan
    print(sorted(list(combined_df.columns)))

    print("\n--- MISSING DATA SENSOR (Top 10 Worst Columns) ---")
    missing_data = combined_df.isnull().sum().sort_values(ascending=False)
    print(missing_data.head(10))

    # 4. Save a small sample for visual inspection
    sample_path = os.path.join("data", "processed", "sdr_sample.csv")
    combined_df.head(100).to_csv(sample_path, index=False)
    print(f"\nSaved a 100-row sample to {sample_path} for quick viewing.")

if __name__ == "__main__":
    load_and_inspect()