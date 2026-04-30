import re

def parse_openstack(log: str):

    try:
        # Timestamp
        timestamp_match = re.search(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d+", log)
        timestamp = timestamp_match.group() if timestamp_match else None

        # Log level
        level_match = re.search(r"\b(INFO|ERROR|WARNING|DEBUG)\b", log)
        level = level_match.group() if level_match else "INFO"

        # Status code
        status_match = re.search(r"status:\s*(\d+)", log)
        status = int(status_match.group(1)) if status_match else 200

        # Latency / time
        time_match = re.search(r"time:\s*([0-9.]+)", log)
        latency = float(time_match.group(1)) if time_match else 0.0

        return {
            "timestamp": timestamp,
            "level": level,
            "status": status,
            "latency": latency,
            "message": log
        }

    except Exception as e:
        print("Parse error:", e)
        return None