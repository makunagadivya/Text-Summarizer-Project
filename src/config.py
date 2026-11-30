MODEL_CHECKPOINT = "t5-small"
PREFIX = "summarize: "
MAX_INPUT_LEN = 512
MAX_TARGET_LEN = 128
TRAIN_SIZE = 20000
VAL_SIZE = 1000
import os

LOCAL_MODEL = "models/summarizer"
HUB_MODEL = "DivyaMaku/t5-summarizer"
MODEL_DIR = os.getenv("MODEL_DIR") or (LOCAL_MODEL if os.path.isdir(LOCAL_MODEL) else HUB_MODEL)