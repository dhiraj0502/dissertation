import os
from parse_logs import parse_logs
from preprocess_sequences import preprocess_sequences
from train_logbert import train_logbert
from detect_anomalies import detect_anomalies
from root_cause import map_root_cause
from cluster_incidents import cluster_incidents
from send_incidents import send_incidents

if __name__ == "__main__":
    if not os.path.exists("./parsed/HDFS_2k.log_structured.csv"):
        parse_logs()
    if not os.path.exists("log_sequences_train.csv") or not os.path.exists("log_sequences_test.csv"):
        preprocess_sequences()
    train_logbert()
    detect_anomalies()
    map_root_cause()
    cluster_incidents()
    send_incidents()  # <-- Email gets sent automatically at the end
