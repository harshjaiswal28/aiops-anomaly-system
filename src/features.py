import pandas as pd


def create_features(df: pd.DataFrame):
    """
    Feature engineering for both:
    - Batch logs (pipeline)
    - Single log (API)
    """

    print("\n⚙️ Starting feature engineering...")

    # -----------------------------
    # Ensure correct data types
    # -----------------------------
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    if "status" in df.columns:
        df["status"] = pd.to_numeric(df["status"], errors="coerce")

    if "latency" in df.columns:
        df["latency"] = pd.to_numeric(df["latency"], errors="coerce")

    # Drop invalid timestamps
    if "timestamp" in df.columns:
        df = df.dropna(subset=["timestamp"])

    # -----------------------------
    # Handle missing columns safely (API-safe)
    # -----------------------------
    if "level" not in df.columns:
        df["level"] = "INFO"

    if "status" not in df.columns:
        df["status"] = 200

    if "latency" not in df.columns:
        df["latency"] = 0.0

    # -----------------------------
    # Feature creation
    # -----------------------------
    df["error_flag"] = df["level"].isin(["ERROR", "WARNING"]).astype(int)
    df["success_flag"] = (df["status"] == 200).astype(int)

    # -----------------------------
    # If multiple logs → aggregate
    # If single log → skip grouping
    # -----------------------------
    if "timestamp" in df.columns and len(df) > 1:

        df["minute"] = df["timestamp"].dt.floor("1min")

        features = df.groupby("minute").agg({
            "error_flag": "sum",
            "success_flag": "sum",
            "status": "count",
            "latency": ["mean", "max", "std"]
        })

        features.columns = [
            "error_count",
            "success_count",
            "request_count",
            "avg_latency",
            "max_latency",
            "std_latency"
        ]

    else:
        # API SINGLE LOG PATH
        features = pd.DataFrame({
            "error_count": [df["error_flag"].sum()],
            "success_count": [df["success_flag"].sum()],
            "request_count": [len(df)],
            "avg_latency": [df["latency"].mean()],
            "max_latency": [df["latency"].max()],
            "std_latency": [df["latency"].std()]
        })

    # -----------------------------
    # Derived features
    # -----------------------------
    features["error_rate"] = features["error_count"] / features["request_count"]
    features["success_rate"] = features["success_count"] / features["request_count"]

    # Clean NaN / Inf
    features = features.replace([float("inf"), -float("inf")], 0)
    features = features.fillna(0)

    print("Features created")
    print(features.head())

    return features