import pandas as pd, torch
from transformers import BertTokenizer, BertForMaskedLM
from utils import set_seed

MODEL_DIR = "./logbert_model"
TEST_FILE = "log_sequences_test.csv"
ANOMALY_RESULTS = "anomaly_results.csv"

def detect_anomalies():
    set_seed()
    print("Detecting anomalies on test set...")
    tokenizer = BertTokenizer.from_pretrained(MODEL_DIR)
    model = BertForMaskedLM.from_pretrained(MODEL_DIR)
    model.eval()

    df = pd.read_csv(TEST_FILE)
    sequences = df["Sequence"].apply(eval).tolist()
    session_ids = df["SessionID"].tolist()

    def anomaly_score(seq):
        text = " ".join([str(e) for e in seq])
        enc = tokenizer(text, return_tensors="pt", truncation=True, max_length=32)
        with torch.no_grad():
            out = model(**enc, labels=enc["input_ids"])
        return out.loss.item()

    scores = [anomaly_score(seq) for seq in sequences]
    threshold = pd.Series(scores).quantile(0.95)
    preds = [1 if s > threshold else 0 for s in scores]

    results = pd.DataFrame({"SessionID": session_ids, "Sequence": sequences, "Anomaly": preds})
    results.to_csv(ANOMALY_RESULTS, index=False)
    print(f"Anomalies detected: {sum(preds)} / {len(preds)} (on test set)")

if __name__ == "__main__":
    detect_anomalies()
