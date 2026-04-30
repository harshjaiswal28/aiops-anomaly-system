import pandas as pd

from ingestion import load_logs
from parser_router import route_parser
from features import create_features
from model import train_model


def parse_logs_multi(logs):
    parsed = []

    for entry in logs:
        result = route_parser(entry["log"], entry["log_type"])

        if result:
            parsed.append(result)

    df = pd.DataFrame(parsed)

    print(" Parsed logs")
    print(df.head())

    return df


def run_pipeline():
    print(" Starting Multi-Log AIOps Pipeline...\n")

    # Step 1: Load logs
    logs = load_logs()

    # Step 2: Parse logs (multi-log support)
    parsed_df = parse_logs_multi(logs)

    # Step 3: Feature engineering
    features = create_features(parsed_df)

    # Step 4: Model
    model, results = train_model(features)

    print("\n Anomaly distribution:")
    print(results["anomaly"].value_counts())

    print("\n Pipeline completed successfully")

    return results


if __name__ == "__main__":
    run_pipeline()