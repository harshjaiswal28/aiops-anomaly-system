import os
import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest


# Create absolute path to models folder
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "isolation_forest.pkl")


def train_model(features: pd.DataFrame):
    print("\n Training Isolation Forest model...")

    # Ensure models directory exists
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Keep feature column order (VERY IMPORTANT for API)
    feature_columns = features.columns.tolist()

    # Initialize model
    model = IsolationForest(
        n_estimators=200,
        contamination=0.15,
        random_state=42
    )

    # Train
    model.fit(features)

    # Predict
    features["anomaly"] = model.predict(features)

    # Save model + metadata
    joblib.dump({
        "model": model,
        "features": feature_columns
    }, MODEL_PATH)

    print(" Model trained & saved at:", MODEL_PATH)

    # Show anomaly distribution
    print("\n📊 Anomaly distribution:")
    print(features["anomaly"].value_counts())

    print("\nSample output:")
    print(features.head())

    return model, features