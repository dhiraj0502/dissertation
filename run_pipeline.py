from parse_logs import parse_logs
from preprocess_sequences import preprocess_sequences
from train_logbert import train_logbert
from detect_anomalies import detect_anomalies
from root_cause import map_root_cause
from cluster_incidents import cluster_incidents

if __name__ == "__main__":
    parse_logs()
    preprocess_sequences()
    train_logbert()
    detect_anomalies()
    map_root_cause()
    cluster_incidents()
