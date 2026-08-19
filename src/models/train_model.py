import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, accuracy_score

def train_risk_model():
    print("1. Loading feature matrix...")
    file_path = os.path.join("data", "processed", "ml_features_2020_2025.csv")
    df = pd.read_csv(file_path)

    print("2. Converting text columns to numbers for the ML model...")
    # Machine learning models only understand numbers, so we encode aircraft models and components
    le_model = LabelEncoder()
    df['MODEL_CODE'] = le_model.fit_transform(df['MODEL'].astype(str))
    
    le_comp = LabelEncoder()
    df['COMP_CODE'] = le_comp.fit_transform(df['COMPONENT'].astype(str))

    # Define our input features (X) and what we are predicting (y)
    features = ['MODEL_CODE', 'COMP_CODE', 'PREV_YEAR_COUNT']
    target = 'RISK_FLAG'

    print("3. Splitting data (Train: 2020-2024 | Test: 2025)...")
    train_data = df[df['YEAR'] < 2025]
    test_data = df[df['YEAR'] == 2025]

    X_train = train_data[features]
    y_train = train_data[target]
    X_test = test_data[features]
    y_test = test_data[target]

    print(f"Training on {len(X_train):,} records. Testing on {len(X_test):,} records.")

    print("4. Training the Random Forest Algorithm...")
    # Create a forest of 100 decision trees
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    rf_model.fit(X_train, y_train)

    print("5. Evaluating the Model on 2025 data...")
    predictions = rf_model.predict(X_test)
    
    accuracy = accuracy_score(y_test, predictions)
    print(f"\n--- MODEL RESULTS ---")
    print(f"Overall Accuracy: {accuracy * 100:.1f}%\n")
    
    # This report shows Precision (how many predicted risks were real) and Recall (how many real risks we caught)
    print(classification_report(y_test, predictions, target_names=['Low Risk', 'High Risk']))

    # 6. Show a real prediction example
    print("\n--- SAMPLE PREDICTIONS FOR 2025 ---")
    sample_results = test_data[['MODEL', 'COMPONENT', 'PREV_YEAR_COUNT', 'RISK_FLAG']].copy()
    sample_results['PREDICTED_RISK'] = predictions
    
    # Show a few examples where the model predicted High Risk (1)
    high_risk_predictions = sample_results[sample_results['PREDICTED_RISK'] == 1].head(5)
    print(high_risk_predictions.to_string(index=False))

if __name__ == "__main__":
    train_risk_model()