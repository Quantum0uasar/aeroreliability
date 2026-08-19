import os
import pandas as pd
from sqlalchemy import create_engine
import getpass

def load_to_db():
    # This will automatically resolve to 'jaideepsingh' based on your Mac user
    user = getpass.getuser()
    
    print(f"1. Connecting to local PostgreSQL database: {user}...")
    engine = create_engine(f'postgresql://localhost/{user}')

    print("2. Loading cleaned SDR data into database...")
    sdr_path = os.path.join("data", "processed", "cleaned_sdr_2020_2025.csv")
    df_sdr = pd.read_csv(sdr_path)
    
    # Creates the table and inserts all rows
    df_sdr.to_sql('sdr_reports', engine, if_exists='replace', index=False)
    print(f"-> Successfully loaded {len(df_sdr):,} rows into 'sdr_reports' table.")

    print("3. Loading ML Risk Features into database...")
    ml_path = os.path.join("data", "processed", "ml_features_2020_2025.csv")
    df_ml = pd.read_csv(ml_path)
    
    df_ml.to_sql('ml_risk_features', engine, if_exists='replace', index=False)
    print(f"-> Successfully loaded {len(df_ml):,} rows into 'ml_risk_features' table.")

    print("\nDatabase load complete! The data is now ready for a web API.")

if __name__ == "__main__":
    load_to_db()
