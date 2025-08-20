import pandas as pd

PARSED_DIR = "./parsed"
LOG_FILE = "HDFS_2k.log"
ANOMALY_RESULTS = "anomaly_results.csv"

def map_root_cause():
    print("Mapping anomalies to probable root causes..")

    parsed_logs = pd.read_csv(f"{PARSED_DIR}/{LOG_FILE}_structured.csv")
    anomalies = pd.read_csv(ANOMALY_RESULTS)

    reports = []

    print("\nDetailed Incident Reports:")
    for _, row in anomalies[anomalies["Anomaly"] == 1].iterrows():
        seq = row["Sequence"]
        seq = eval(seq) if isinstance(seq, str) else seq

        # Root cause → most frequent component in that sequence
        components = parsed_logs[parsed_logs["EventTemplate"].isin(
            parsed_logs["EventTemplate"].unique()[seq]
        )]["Component"].value_counts()
        root_cause = components.idxmax() if not components.empty else "Unknown"

        pid, timestamp = "Unknown", "Unknown"

        session_id = str(row["SessionID"])
        if session_id.startswith("blk_"):  
            log_line = parsed_logs[parsed_logs["Content"].str.contains(session_id)].head(1)
            if not log_line.empty:
                pid = log_line["Pid"].values[0]
                timestamp = f"{log_line['Date'].values[0]} {log_line['Time'].values[0]}"

        elif session_id.startswith("session_"):  
            try:
                log_idx = int(session_id.split("_")[-1])
                if log_idx < len(parsed_logs):
                    log_line = parsed_logs.iloc[log_idx]
                    pid = log_line["Pid"]
                    timestamp = f"{log_line['Date']} {log_line['Time']}"
            except Exception:
                pass

        # Print
        print(f"PID={pid} | Root Cause: {root_cause} | Timestamp={timestamp}")

        reports.append({
            "PID": pid,
            "RootCause": root_cause,
            "Timestamp": timestamp
        })

    # Save to CSV
    report_df = pd.DataFrame(reports)
    report_df.to_csv("incident_reports.csv", index=False)
    print("\nIncident reports saved to incident_reports.csv")

if __name__ == "__main__":
    map_root_cause()
