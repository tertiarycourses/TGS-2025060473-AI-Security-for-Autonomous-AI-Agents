#!/usr/bin/env python3
"""Lab 1, optional: publish outputs/site/ to a PUBLIC Hugging Face Space from the terminal.
The browser upload in the lab steps does the same job with no token at all.
Usage:  set HF_TOKEN in your own terminal first (never paste a token into the agent's chat), then
        python3 scripts/deploy_space.py <your-hf-username>/lumiwyn-wealth
Needs:  pip install huggingface_hub. The token needs write access; delete it after class."""
import os, subprocess, sys
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_site.py")
if subprocess.run([sys.executable, here, "outputs/site/index.html"]).returncode != 0:
    sys.exit("check_site.py did not pass. Nothing was published.")
if len(sys.argv) < 2 or "/" not in sys.argv[1]: sys.exit("Usage: python3 scripts/deploy_space.py <username>/<space-name>")
tok = os.environ.get("HF_TOKEN")
if not tok: sys.exit("HF_TOKEN is not set in this terminal. Set it yourself; do not give it to the agent.")
from huggingface_hub import HfApi
api = HfApi(token=tok); repo = sys.argv[1]
api.create_repo(repo_id=repo, repo_type="space", space_sdk="static", private=False, exist_ok=True)
api.upload_folder(repo_id=repo, repo_type="space", folder_path="outputs/site", commit_message="Lab 1: Lumiwyn Wealth & Advisory (fictional)")
print(f"Published: https://huggingface.co/spaces/{repo}")
print(f"Direct page: https://{repo.replace('/', '-').replace('_', '-').lower()}.static.hf.space")
