import os
import pandas as pd
import numpy as np

def engineer_features():
    print("1. Loading clean data...")
    file_path = os.path.join("data", "processed", "cleaned_sdr_2020_2025.csv")
    df = pd.read_csv(file_path)

    print("2. Filtering out useless component labels...")
    # We cannot predict a failure if the mechanic wrote "UNKNOWN" or "NONE"
    invalid_components = ['UNKNOWN', 'NONE', 'NAN']
    df = df[~df['COMPONENT'].isin(invalid_components)]

    print("3. Aggregating reports by Year, Model, and Component...")
    # Count how many reports exist for each specific part on each specific plane per year
    grouped = df.groupby(['YEAR', 'MANUFACTURER', 'MODEL', 'COMPONENT']).size().reset_index(name='REPORT_COUNT')

    print("4. Calculating Year-over-Year (YoY) trends...")
    # Sort chronologically so we can compare a year to the previous year
    grouped = grouped.sort_values(by=['MANUFACTURER', 'MODEL', 'COMPONENT', 'YEAR'])

    # Shift the report count down by 1 row to see the previous year's count (grouped by plane and part)
    grouped['PREV_YEAR_COUNT'] = grouped.groupby(['MODEL', 'COMPONENT'])['REPORT_COUNT'].shift(1)
    
    # If there is no previous year data, assume 0
    grouped['PREV_YEAR_COUNT'] = grouped['PREV_YEAR_COUNT'].fillna(0)

    # Calculate the percentage change
    grouped['YOY_CHANGE'] = np.where(
        grouped['PREV_YEAR_COUNT'] > 0, 
        (grouped['REPORT_COUNT'] - grouped['PREV_YEAR_COUNT']) / grouped['PREV_YEAR_COUNT'], 
        0
    )

    print("5. Defining the Machine Learning Target (RISK_FLAG)...")
    # Flag a component for review if reports increased by more than 20% year-over-year
    grouped['RISK_FLAG'] = (grouped['YOY_CHANGE'] > 0.20).astype(int)

    print("\n--- FEATURE MATRIX PREVIEW ---")
    print(grouped[['YEAR', 'MODEL', 'COMPONENT', 'REPORT_COUNT', 'YOY_CHANGE', 'RISK_FLAG']].head(10).to_string())

    print(f"\nTotal ML Training Rows: {len(grouped):,}")
    print(f"Total High-Risk Flags: {grouped['RISK_FLAG'].sum():,}")

    # 6. Save the ML-ready dataset
    output_path = os.path.join("data", "processed", "ml_features_2020_2025.csv")
    grouped.to_csv(output_path, index=False)
    print(f"\nFeature matrix saved to {output_path}")

if __name__ == "__main__":
    engineer_features()
