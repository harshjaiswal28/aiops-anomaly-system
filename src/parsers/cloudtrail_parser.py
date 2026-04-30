import json

def parse_cloudtrail(log):
    data = json.loads(log)

    return {
        "timestamp": data.get("eventTime"),
        "log_type": "cloudtrail",
        "service": data.get("eventSource"),
        "level": "WARNING" if data.get("errorCode") else "INFO",
        "status": data.get("responseElements"),
        "latency": None,
        "message": log
    }