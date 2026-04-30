from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
import pandas as pd

from src.parser_router import route_parser
from src.features import create_features


# -----------------------------
# FastAPI app
# -----------------------------
app = FastAPI(title="AIOps Anomaly Detection API")


# -----------------------------
# Load trained model
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "isolation_forest.pkl")

saved = joblib.load(MODEL_PATH)

model = saved["model"]
feature_columns = saved["features"]

print("✅ Model loaded successfully")


# -----------------------------
# Request schema
# -----------------------------
class LogRequest(BaseModel):
    log: str
    log_type: str = "openstack"


# -----------------------------
# Health check
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "AIOps API is running 🚀"
    }


# -----------------------------
# Prediction endpoint
# -----------------------------
@app.post("/predict")
def predict(request: LogRequest):

    try:
        # Step 1: Parse raw log
        parsed = route_parser(request.log, request.log_type)

        if not parsed:
            return {"error": "Unable to parse log"}

        # Step 2: Convert parsed log → DataFrame
        df = pd.DataFrame([parsed])

        # Step 3: Feature engineering
        features = create_features(df)

        # Step 4: Align features with training columns (VERY IMPORTANT)
        features = features.reindex(columns=feature_columns, fill_value=0)

        # Step 5: Predict anomaly
        prediction = model.predict(features)[0]

        return {
            "anomaly": int(prediction),
            "message": " Anomaly detected" if prediction == -1 else "✅ Normal",
            "log_type": request.log_type
        }

    except Exception as e:
        return {
            "error": str(e)
        }