from fastapi import FastAPI
from sqlalchemy import create_engine
import pandas as pd
import getpass

# Initialize the API application
app = FastAPI(title="AeroReliability API", version="1.0")

# Connect to PostgreSQL
user = getpass.getuser()
engine = create_engine(f'postgresql://localhost/{user}')

@app.get("/")
def read_root():
    return {"status": "AeroReliability API is running securely."}

@app.get("/api/v1/high-risk")
def get_high_risk_components():
    # Query the database for the components our ML model flagged as High Risk (1) in 2025
    query = """
    SELECT "MODEL", "COMPONENT", "PREV_YEAR_COUNT" 
    FROM ml_risk_features 
    WHERE "RISK_FLAG" = 1 AND "YEAR" = 2025 
    ORDER BY "PREV_YEAR_COUNT" DESC 
    LIMIT 10
    """
    df = pd.read_sql(query, engine)
    # Convert the Pandas DataFrame into a JSON format the web frontend can read
    return df.to_dict(orient="records")

@app.get("/api/v1/top-components/{aircraft_model}")
def get_top_components(aircraft_model: str):
    # Query the database for a specific aircraft model (e.g., '737')
    query = f"""
    SELECT "COMPONENT", SUM("REPORT_COUNT") as total_reports 
    FROM ml_risk_features 
    WHERE "MODEL" LIKE '%%{aircraft_model}%%' 
    GROUP BY "COMPONENT" 
    ORDER BY total_reports DESC 
    LIMIT 5
    """
    df = pd.read_sql(query, engine)
    return df.to_dict(orient="records")
