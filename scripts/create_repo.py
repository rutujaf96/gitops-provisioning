import os
import sys
import json
import requests
import subprocess
from structure_config import STRUCTURES

# 1. Git Provider Functions

def create_github_repo(repo_name):
    print(f"Creating GitHub repo: {repo_name}...")
    GH_TOKEN = os.environ.get('GITHUB_TOKEN')
    GH_USER = os.environ.get('GITHUB_USERNAME', 'rutujaf96')
    url = "https://api.github.com/user/repos"
    headers = {"Authorization": f"token {GH_TOKEN}", "Accept": "application/vnd.github.v3+json"}
    payload = {"name": repo_name, "private": True, "auto_init": False}

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 201:
        print("GitHub Repo created successfully!")
        return response.json()['html_url'], f"https://oauth2:{GH_TOKEN}@github.com/{GH_USER}/{repo_name}.git"
    elif response.status_code == 422:
        print("Repo already exists. Proceeding...")
        return f"https://github.com/{GH_USER}/{repo_name}", f"https://oauth2:{GH_TOKEN}@github.com/{GH_USER}/{repo_name}.git"
    else:
        print(f"Error: {response.text}")
        sys.exit(1)


def create_gitlab_repo(repo_name):
    print(f"Creating GitLab repo: {repo_name}...")
    GL_TOKEN = os.environ.get('GITLAB_TOKEN')
    GL_GROUP = os.environ.get('GITLAB_GROUP')
    if not GL_GROUP:
        print("Error: GITLAB_GROUP environment variable is not set")
        sys.exit(1)

    headers = {"PRIVATE-TOKEN": GL_TOKEN}

    # Step 1: Look up the group's namespace_id, matching the exact full_path
    ns_resp = requests.get(
        f"https://gitlab.com/api/v4/namespaces?search={GL_GROUP}",
        headers=headers
    )
    if ns_resp.status_code != 200:
        print(f"Error: Namespace lookup failed: {ns_resp.status_code} {ns_resp.text}")
        sys.exit(1)

    namespaces = ns_resp.json()
    group_ns = [n for n in namespaces if n.get('kind') == 'group' and n.get('full_path') == GL_GROUP]
    if not group_ns:
        print(f"Error: Group namespace '{GL_GROUP}' not found. Available: {[n.get('full_path') for n in namespaces]}")
        sys.exit(1)

    namespace_id = group_ns[0]['id']
    print(f"Resolved namespace_id: {namespace_id}")

    # Step 2: Pass namespace_id when creating the project
    url = "https://gitlab.com/api/v4/projects"
    payload = {
        "name": repo_name,
        "visibility": "private",
        "namespace_id": namespace_id
    }

    response = requests.post(url, headers=headers, data=payload)
    print(f"GitLab create response: {response.status_code} {response.text}")

    if response.status_code == 201:
        print("GitLab Repo created successfully!")
        return response.json()['web_url'], f"https://oauth2:{GL_TOKEN}@gitlab.com/{GL_GROUP}/{repo_name}.git"
    elif response.status_code == 400 and "has already been taken" in response.text:
        print("Repo already exists. Proceeding...")
        return f"https://gitlab.com/{GL_GROUP}/{repo_name}", f"https://oauth2:{GL_TOKEN}@gitlab.com/{GL_GROUP}/{repo_name}.git"
    else:
        print(f"Error: {response.text}")
        sys.exit(1)


def create_bitbucket_repo(repo_name):
    print(f"Creating Bitbucket repo: {repo_name}...")
    BB_TOKEN = os.environ.get('BITBUCKET_TOKEN')
    BB_WORKSPACE = os.environ.get('BITBUCKET_WORKSPACE', 'your-workspace')
    url = f"https://api.bitbucket.org/2.0/repositories/{BB_WORKSPACE}/{repo_name}"
    headers = {"Authorization": f"Bearer {BB_TOKEN}"}
    payload = {"is_private": True, "scm": "git"}

    response = requests.put(url, headers=headers, json=payload)
    if response.status_code in [200, 201]:
        print("Bitbucket Repo created successfully!")
        return response.json()['links']['html']['href'], f"https://x-token-auth:{BB_TOKEN}@bitbucket.org/{BB_WORKSPACE}/{repo_name}.git"
    else:
        print(f"❌ Error: {response.text}")
        sys.exit(1)


# ==========================================
# 2. Folder Structure & Push Functions
# ==========================================

def create_folder_structure(base_dir, infra_tool):
    print(f"Creating complete empty folder structure for {infra_tool}...")
    os.makedirs(base_dir, exist_ok=True)

    config = STRUCTURES.get(infra_tool)
    if not config:
        print(f"❌ Error: No structure defined for {infra_tool}")
        sys.exit(1)

    folders = config["folders"]
    files = config["files"]

    for folder in folders:
        os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

    for file in files:
        file_path = os.path.join(base_dir, file)
        if os.path.dirname(file_path):
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
        open(file_path, 'w').close()

    print(f"Folder structure for {infra_tool} created successfully!")


def push_to_repo(auth_url, local_dir, repo_name):
    print("Pushing structure to repository...")
    subprocess.run(["git", "clone", auth_url], check=True)
    subprocess.run(f"cp -r {local_dir}/* {repo_name}/", shell=True, check=True)

    os.chdir(repo_name)
    subprocess.run(["git", "config", "user.email", "platform@automation.com"], check=True)
    subprocess.run(["git", "config", "user.name", "Platform Bot"], check=True)
    subprocess.run(["git", "checkout", "-b", "main"], check=False)
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Initial folder structure"], check=True)
    subprocess.run(["git", "push", "-u", "origin", "main", "--force"], check=True)

    os.chdir("..")
    subprocess.run(["rm", "-rf", repo_name, local_dir], check=True)
    print("Structure pushed successfully!")


# 3. Main Function (GitOps Logic)

def main():
    print("Starting GitOps Provisioning...")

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

    if provider == "GITHUB":
        web_url, auth_url = create_github_repo(repo_name)
    elif provider == "GITLAB":
        web_url, auth_url = create_gitlab_repo(repo_name)
    elif provider == "BITBUCKET":
        web_url, auth_url = create_bitbucket_repo(repo_name)
    else:
        print(f"Unsupported provider: {provider}")
        sys.exit(1)

    base_dir = f"temp_{repo_name}"
    create_folder_structure(base_dir, infra_tool)
    push_to_repo(auth_url, base_dir, repo_name)

    print("\n" + "="*50)
    print(f"SUCCESS! Repository URL: {web_url}")
    print("="*50 + "\n")


if __name__ == "__main__":
    main()
