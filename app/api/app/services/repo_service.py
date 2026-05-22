from git import Repo
from pathlib import Path


def clone_repo(repo_url: str):

    repo_name = repo_url.split("/")[-1].replace(".git", "")

    repo_path = Path("repositories") / repo_name

    if not repo_path.exists():
        Repo.clone_from(repo_url, repo_path)

    return {
        "success": True,
        "repo_path": str(repo_path)
    }