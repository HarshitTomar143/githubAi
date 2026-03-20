import os
import git 

REPO_BASE_PATH = "repos"

def clone_repository(repo_url: str):
    repo_name = repo_url.split("/")[-1].replace(".git","")
    repo_path = os.path.join(REPO_BASE_PATH, repo_name)

    # if repository already exists then skip cloning
    if os.path.exists(repo_path):
        return repo_path
    
    git.Repo.clone_from(repo_url, repo_path)

    return repo_path