# scripts/create_repo.py
import os
import sys
import json
import requests
import subprocess
from structure_config import STRUCTURES

def main():
    print("Starting GitOps Provisioning...")
    
    # read config.json 
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
            provider = config.get('git_provider')
            repo_name = config.get('repo_name')
            infra_tool = config.get('infra_tool')
    except Exception as e:
        print(f"Error reading config.json: {e}")
        sys.exit(1)

    print(f"Configuration loaded -> Provider: {provider}, Repo: {repo_name}, Tool: {infra_tool}")

    # 1. create repo
    if provider == "GITHUB":
        web_url, auth_url = create_github_repo(repo_name)
    elif provider == "GITLAB":
        web_url, auth_url = create_gitlab_repo(repo_name)
    elif provider == "BITBUCKET":
        web_url, auth_url = create_bitbucket_repo(repo_name)
    else:
        print(f"Unsupported provider: {provider}")
        sys.exit(1)

    # 2.create structure
    base_dir = f"temp_{repo_name}"
    create_folder_structure(base_dir, infra_tool)
    
    # 3. push
    push_to_repo(auth_url, base_dir, repo_name)

    print("\n" + "="*50)
    print(f"SUCCESS! Repository URL: {web_url}")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()