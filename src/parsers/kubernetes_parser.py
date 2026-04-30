import re

def parse_kubernetes(log):
    return {
        "timestamp": extract_time(log),
        "log_type": "kubernetes",
        "service": extract_pod(log),
        "level": "ERROR" if "error" in log.lower() else "INFO",
        "status": None,
        "latency": None,
        "message": log
    }