import os
import glob
import pandas as pd

def clean_sdr_data():
    print("1. Loading raw CSVs...")
    path = os.path.join("data", "raw", "faa_sdr")
    all_files = glob.glob(os.path.join(path, "*.csv"))
    
    df = pd.concat((pd.read_csv(f, low_memory=False) for f in all_files), ignore_index=True)
    initial_rows = len(df)

    # 2. Map the FAA's actual column names to our standard database names
    columns_mapping = {
        'RegistryNNumber': 'TAIL_NUMBER',
        'AircraftMake': 'MANUFACTURER',
        'AircraftModel': 'MODEL',
        'PartName': 'COMPONENT',
        'JASCCode': 'JASC_CODE',
        'DifficultyDate': 'DATE',
        'Discrepancy': 'REMARKS'
    }
    
    # Keep only the mapped columns and rename them
    available_cols = [col for col in columns_mapping.keys() if col in df.columns]
    df = df[available_cols].rename(columns=columns_mapping)

    print("2. Standardizing Text Data...")
    string_columns = df.select_dtypes(include=['object']).columns
    for col in string_columns:
        df[col] = df[col].astype(str).str.upper().str.strip()

    print("3. Normalizing Manufacturers (The 'Boeing' Problem)...")
    if 'MANUFACTURER' in df.columns:
        df['MANUFACTURER'] = df['MANUFACTURER'].replace({
            r'.*BOEING.*': 'BOEING',
            r'.*AIRBUS.*': 'AIRBUS',
            r'.*BOMBARDIER.*': 'BOMBARDIER',
            r'.*EMBRAER.*': 'EMBRAER',
            r'.*CESSNA.*': 'CESSNA'
        }, regex=True)

    print("4. Handling Dates...")
    if 'DATE' in df.columns:
        df['DATE'] = pd.to_datetime(df['DATE'], errors='coerce')
        df['YEAR'] = df['DATE'].dt.year

    print("5. Removing Useless Rows...")
    # Drop rows where critical identifying info is completely missing
    critical_columns = ['MANUFACTURER', 'MODEL', 'DATE']
    df = df.dropna(subset=[col for col in critical_columns if col in df.columns])

    final_rows = len(df)
    print(f"\n--- CLEANING SUMMARY ---")
    print(f"Initial Rows: {initial_rows:,}")
    print(f"Cleaned Rows: {final_rows:,}")
    print(f"Rows Removed: {initial_rows - final_rows:,} ({(initial_rows - final_rows)/initial_rows*100:.1f}%)")

    # 6. Save the perfectly clean dataset
    output_path = os.path.join("data", "processed", "cleaned_sdr_2020_2025.csv")
    df.to_csv(output_path, index=False)
    print(f"\nCleaned dataset saved to {output_path}")

if __name__ == "__main__":
    clean_sdr_data()