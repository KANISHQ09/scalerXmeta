import os
from huggingface_hub import HfApi

# Use environment variable to prevent secret leakage
api = HfApi(token=os.environ.get("HF_TOKEN"))
repo_id = "Kantik09/reproducibility-auditor"

print("Uploading files to Space (with env/ included)...")
try:
    api.upload_folder(
        folder_path=".",
        repo_id=repo_id,
        repo_type="space",
        ignore_patterns=[".kilo/**", "reupload.py", "__pycache__/**", "*.pyc", ".git/**"]
    )
    api.upload_folder(
        folder_path="./env",
        path_in_repo="env",
        repo_id=repo_id,
        repo_type="space",
        allow_patterns=["**/*"]
    )
    print("Upload complete: https://huggingface.co/spaces/" + repo_id)
except Exception as e:
    print(f"Upload failed: {e}")
