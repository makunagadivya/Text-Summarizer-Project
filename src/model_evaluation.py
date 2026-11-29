import evaluate
from src.data_ingestion import load_data
from src.predict import summarize

_, val = load_data()
val = val.select(range(100))

preds = [summarize(a) for a in val["article"]]

rouge = evaluate.load("rouge")
print(rouge.compute(predictions=preds, references=val["highlights"]))