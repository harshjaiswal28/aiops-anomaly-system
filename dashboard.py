import streamlit as st
import pandas as pd
import joblib
import os

from src.parser_router import route_parser
from src.features import create_features

st.set_page_config(page_title="AIOps Dashboard", layout="wide")

st.title("🚀 AIOps Anomaly Detection Dashboard")

# -----------------------------
# Load model
# -----------------------------
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "models", "isolation_forest.pkl")

saved = joblib.load(MODEL_PATH)
model = saved["model"]
feature_columns = saved["features"]

# -----------------------------
# File Upload
# -----------------------------
st.sidebar.header("Upload Logs")

uploaded_file = st.sidebar.file_uploader("Upload log file", type=["txt"])

log_type = st.sidebar.selectbox(
    "Log Type",
    ["openstack"]
)

# -----------------------------
# Process logs
# -----------------------------
if uploaded_file:

    logs = uploaded_file.read().decode("utf-8").splitlines()

    parsed_logs = []

    for log in logs:
        parsed = route_parser(log, log_type)
        if parsed:
            parsed_logs.append(parsed)

    df = pd.DataFrame(parsed_logs)

    st.subheader("📄 Parsed Logs")
    st.dataframe(df.head())

    # Feature engineering
    features = create_features(df)

    # Align features
    features = features.reindex(columns=feature_columns, fill_value=0)

    # Predict
    features["anomaly"] = model.predict(features)

    # -----------------------------
    # Visualization
    # -----------------------------
    st.subheader("📊 Anomaly Detection Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Points", len(features))
        st.metric("Anomalies", (features["anomaly"] == -1).sum())

    with col2:
        st.metric("Normal", (features["anomaly"] == 1).sum())

    st.line_chart(features["avg_latency"])

    st.subheader("🚨 Anomaly Points")
    st.dataframe(features[features["anomaly"] == -1])

# -----------------------------
# Real-time prediction
# -----------------------------
st.sidebar.header("Real-time Prediction")

log_input = st.sidebar.text_area("Enter a log")

if st.sidebar.button("Predict"):

    parsed = route_parser(log_input, log_type)

    if parsed:
        df = pd.DataFrame([parsed])
        features = create_features(df)
        features = features.reindex(columns=feature_columns, fill_value=0)

        prediction = model.predict(features)[0]

        if prediction == -1:
            st.sidebar.error("🚨 Anomaly detected")
        else:
            st.sidebar.success("✅ Normal log")
    else:
        st.sidebar.warning("Unable to parse log")