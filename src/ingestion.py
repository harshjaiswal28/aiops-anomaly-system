import os

DATA_DIR = "data/raw"


def read_file(filepath, log_type):
    logs = []

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            logs.append({
                "log": line.strip(),
                "log_type": log_type
            })

    return logs


def load_logs():
    logs = []

    # OpenStack logs
    logs += read_file(os.path.join(DATA_DIR, "openstack_normal1.log"), "openstack")
    logs += read_file(os.path.join(DATA_DIR, "openstack_normal2.log"), "openstack")
    logs += read_file(os.path.join(DATA_DIR, "openstack_abnormal.log"), "openstack")

    print(f"✅ Loaded {len(logs)} logs")

    return logs


if __name__ == "__main__":
    load_logs()