import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from src.config import MODEL_DIR, MODEL_CHECKPOINT, PREFIX, MAX_INPUT_LEN

device = "cuda" if torch.cuda.is_available() else "cpu"
tokenizer = AutoTokenizer.from_pretrained(MODEL_CHECKPOINT)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_DIR).to(device)
model.eval()


def summarize(text, max_len=130, min_len=30):
    inputs = tokenizer(PREFIX + text, return_tensors="pt",
                       max_length=MAX_INPUT_LEN, truncation=True).to(device)
    with torch.no_grad():
        ids = model.generate(
            **inputs,
            max_length=max_len,
            min_length=min_len,
            num_beams=4,
            no_repeat_ngram_size=3,
            early_stopping=True,
        )
    return tokenizer.decode(ids[0], skip_special_tokens=True)