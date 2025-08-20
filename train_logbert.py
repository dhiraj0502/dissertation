import os
import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import BertTokenizer, BertForMaskedLM
from torch.optim import AdamW
from tqdm import tqdm

SEQUENCES_FILE = "log_sequences.csv"
TRAIN_FILE = "log_sequences_train.csv"
MODEL_DIR = "./logbert_model"

# -------------------------------
# DATASET CLASS
# -------------------------------
class LogDataset(Dataset):
    def __init__(self, sequences, tokenizer, max_len=32):
        self.sequences = sequences
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, idx):
        seq = [str(e) for e in self.sequences[idx]]
        text = " ".join(seq)
        encoding = self.tokenizer(
            text,
            padding="max_length",
            truncation=True,
            max_length=self.max_len,
            return_tensors="pt"
        )
        return {key: val.squeeze(0) for key, val in encoding.items()}

# -------------------------------
# TRAIN FUNCTION
# -------------------------------
def train_logbert():
    if os.path.exists(MODEL_DIR):
        print("Model already exists. Skipping training...")
        return

    print("Training LogBERT model...")
    df = pd.read_csv(TRAIN_FILE)
    sequences = df["Sequence"].apply(eval).tolist()

    tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
    model = BertForMaskedLM.from_pretrained("bert-base-uncased")

    dataset = LogDataset(sequences, tokenizer)
    loader = DataLoader(dataset, batch_size=16, shuffle=True)
    optimizer = AdamW(model.parameters(), lr=5e-5)

    model.train()
    for epoch in range(1):  # 1 epoch for speed, increase if needed
        loop = tqdm(loader, leave=True)
        for batch in loop:
            optimizer.zero_grad()
            outputs = model(
                input_ids=batch["input_ids"],
                attention_mask=batch["attention_mask"],
                labels=batch["input_ids"]
            )
            loss = outputs.loss
            loss.backward()
            optimizer.step()
            loop.set_description(f"Epoch {epoch}")
            loop.set_postfix(loss=loss.item())

    model.save_pretrained(MODEL_DIR)
    tokenizer.save_pretrained(MODEL_DIR)
    print("Model trained and saved.")

if __name__ == "__main__":
    train_logbert()
