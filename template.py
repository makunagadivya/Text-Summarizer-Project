from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format="[%(asctime)s]: %(message)s")

files = [
    "src/__init__.py",
    "src/config.py",
    "src/data_ingestion.py",
    "src/data_transformation.py",
    "src/train.py",
    "src/model_evaluation.py",
    "src/predict.py",
    "app.py",
    "requirements.txt",
]

for f in files:
    path = Path(f)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.touch()
        logging.info(f"Created {path}")
    else:
        logging.info(f"{path} already exists")