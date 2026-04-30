import json

def parse_cloudwatch(log):
    data = json.loads(log)

    return {
        "timestamp": data.get("timestamp"),
        "log_type": "cloudwatch",
        "service": data.get("logGroup"),
        "level": data.get("level", "INFO"),
        "status": data.get("status"),
        "latency": data.get("latency"),
        "message": log
    }