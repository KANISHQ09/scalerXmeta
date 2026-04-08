import os
from huggingface_hub import HfApi

# Use environment variable to prevent secret leakage
api = HfApi(token=os.environ.get("HF_TOKEN"))
repo_id = "Kantik09/reproducibility-auditor"

print("Uploading files in env/ individually...")

for root, dirs, files in os.walk("env"):
    for file in files:
        if file.endswith(".py") or file.endswith(".json") or file.endswith(".yaml"):
            local_path = os.path.join(root, file)
            path_in_repo = local_path.replace("\\", "/")
            print(f"Uploading {local_path} to {path_in_repo}...")
            try:
                api.upload_file(
                    path_or_fileobj=local_path,
                    path_in_repo=path_in_repo,
                    repo_id=repo_id,
                    repo_type="space"
                )
                print(f"Success: {path_in_repo}")
            except Exception as e:
                print(f"Failed to upload {local_path}: {e}")

print("Upload complete.")
