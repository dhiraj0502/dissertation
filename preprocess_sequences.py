import pandas as pd, re, os
from collections import defaultdict
from sklearn.model_selection import train_test_split
from utils import set_seed

PARSED_DIR = "./parsed"
LOG_FILE = "HDFS_2k.log"
SEQUENCES_FILE = "log_sequences.csv"
TRAIN_FILE = "log_sequences_train.csv"
TEST_FILE = "log_sequences_test.csv"

def preprocess_sequences():
    set_seed()
    print("Preprocessing logs into event sequences..")
    df = pd.read_csv(f"{PARSED_DIR}/{LOG_FILE}_structured.csv")

    event_mapping = {event: idx for idx, event in enumerate(df["EventTemplate"].unique())}
    df["EventID"] = df["EventTemplate"].map(event_mapping)

    sessions = defaultdict(list)
    for idx, row in df.iterrows():
        match = re.search(r"(blk_\d+)", row["Content"])
        session_id = match.group(1) if match else f"session_{idx}"
        sessions[session_id].append(row["EventID"])

    df_seq = pd.DataFrame({"SessionID": list(sessions.keys()), "Sequence": list(sessions.values())})
    df_seq.to_csv(SEQUENCES_FILE, index=False)

    train_df, test_df = train_test_split(df_seq, test_size=0.2, random_state=42)
    train_df.to_csv(TRAIN_FILE, index=False)
    test_df.to_csv(TEST_FILE, index=False)

    print(f"Generated {len(train_df)} training sequences and {len(test_df)} test sequences.")

if __name__ == "__main__":
    preprocess_sequences()
