import pandas as pd
from datetime import datetime

LOG_FILE = "HDFS_2k.log"
PARSED_DIR = "./parsed"
ANOMALY_RESULTS = "anomaly_results.csv"

def format_timestamp(date_str, time_str):
    try:
        return datetime.strptime(f"{date_str} {time_str}", "%y%m%d %H%M%S").strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return f"{date_str} {time_str}"

def map_root_cause():
    print("Mapping anomalies to probable root causes...")
    parsed_logs = pd.read_csv(f"{PARSED_DIR}/{LOG_FILE}_structured.csv")
    anomalies = pd.read_csv(ANOMALY_RESULTS)

    reports = []

    print("\n📌 Detailed Incident Reports:")
    for _, row in anomalies[anomalies["Anomaly"] == 1].iterrows():
        seq = eval(str(row["Sequence"])) if isinstance(row["Sequence"], str) else row["Sequence"]

        # Pick the most frequent component in this sequence
        components = parsed_logs[parsed_logs["EventTemplate"].isin(
            parsed_logs["EventTemplate"].unique()[seq]
        )]["Component"].value_counts()
        root_cause = components.idxmax() if not components.empty else "Unknown"

        # Try to extract PID + timestamp
        log_line = parsed_logs[parsed_logs["Content"].str.contains(str(row["SessionID"]))].head(1)
        if not log_line.empty:
            pid = log_line["Pid"].values[0]
            timestamp = format_timestamp(str(log_line["Date"].values[0]), str(log_line["Time"].values[0]))
        else:
            pid, timestamp = "Unknown", "Unknown"

        print(f"PID={pid} | Root Cause: {root_cause} | Timestamp={timestamp}")

        reports.append({
            "PID": pid,
            "RootCause": root_cause,
            "Timestamp": timestamp
        })

    df = pd.DataFrame(reports)
    df.to_csv("incident_reports.csv", index=False)
    print("\n✅ Incident reports saved to incident_reports.csv")
