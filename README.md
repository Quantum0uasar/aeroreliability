# AeroReliability Intelligence

An end-to-end data engineering and predictive maintenance pipeline analyzing Federal Aviation Administration (FAA) Service Difficulty Reports.

## Architecture
* **Data Ingestion:** Python/Pandas pipeline processing 400,000+ raw FAA maintenance logs (2020-2025).
* **Database:** PostgreSQL relational database for robust querying and storage.
* **Machine Learning:** Scikit-Learn Random Forest model identifying components with high year-over-year failure risk (76% accuracy on 2025 blind test data).
* **Backend API:** FastAPI exposing predictive metrics and historical component trends.
* **Frontend:** Next.js / Tailwind CSS dashboard for maintenance intelligence visualization.

## Business Value
Demonstrates the ability to take unstructured regulatory safety data, engineer predictive features, and deploy a full-stack application to aid in aviation maintenance scheduling and risk assessment.
