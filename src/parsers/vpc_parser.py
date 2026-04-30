def parse_vpc(log):
    parts = log.split()

    return {
        "timestamp": parts[10],  # depends on format
        "log_type": "vpc",
        "service": "network",
        "level": "INFO",
        "status": parts[6],  # ACCEPT / REJECT
        "latency": None,
        "message": log
    }