from transformers import AutoTokenizer
from src.config import MODEL_CHECKPOINT, PREFIX, MAX_INPUT_LEN, MAX_TARGET_LEN

tokenizer = AutoTokenizer.from_pretrained(MODEL_CHECKPOINT)


def preprocess(batch):
    inputs = [PREFIX + a for a in batch["article"]]
    model_inputs = tokenizer(inputs, max_length=MAX_INPUT_LEN, truncation=True)
    labels = tokenizer(text_target=batch["highlights"],
                       max_length=MAX_TARGET_LEN, truncation=True)
    model_inputs["labels"] = labels["input_ids"]
    return model_inputs


def tokenize_dataset(ds):
    return ds.map(preprocess, batched=True, remove_columns=ds.column_names)