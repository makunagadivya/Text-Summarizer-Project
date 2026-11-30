from huggingface_hub import HfApi

REPO = "DivyaMaku/t5-summarizer"

api = HfApi()
api.create_repo(REPO, repo_type="model", exist_ok=True)
api.upload_folder(
    folder_path="models/summarizer",
    repo_id=REPO,
    repo_type="model",
    ignore_patterns=["training_args.bin"],
)
print("Uploaded:", REPO)