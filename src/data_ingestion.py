from datasets import load_dataset
from src.config import TRAIN_SIZE, VAL_SIZE


def load_data():
    ds = load_dataset("abisee/cnn_dailymail", "3.0.0")
    train = ds["train"].shuffle(seed=42).select(range(TRAIN_SIZE))
    val = ds["validation"].shuffle(seed=42).select(range(VAL_SIZE))
    return train, val