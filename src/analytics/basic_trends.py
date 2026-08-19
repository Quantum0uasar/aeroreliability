import os
import pandas as pd

def analyze_trends():
    print("Loading clean data...")
    file_path = os.path.join("data", "processed", "cleaned_sdr_2020_2025.csv")
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found. Did the cleaning script finish?")
        return

    df = pd.read_csv(file_path)

    print("\n--- TOP 5 MANUFACTURERS BY REPORT VOLUME ---")
    top_mfg = df['MANUFACTURER'].value_counts().head(5)
    print(top_mfg.to_string())

    print("\n--- TOP 10 MOST REPORTED COMPONENTS (INDUSTRY-WIDE) ---")
    top_components = df['COMPONENT'].value_counts().head(10)
    print(top_components.to_string())

    print("\n--- BOEING 737 SPECIFIC ANALYSIS ---")
    # Filter for Boeing 737 variants (e.g., 737-800, 737-8, 737-MAX)
    b737_df = df[df['MODEL'].astype(str).str.contains('737', na=False)]
    
    print(f"Total 737 Reports: {len(b737_df):,}")
    print("\nTop 5 Failing Components on 737s:")
    top_737_components = b737_df['COMPONENT'].value_counts().head(5)
    print(top_737_components.to_string())

if __name__ == "__main__":
    analyze_trends()