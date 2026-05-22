from git import Repo

from mcp.server import FastMCP
from pathlib import Path
from app.services.repo_service import clone_repo

mcp = FastMCP("junior-developer")


@mcp.tool()
def list_files(directory: str):
    """
    List files in directory
    """

    files = []

    for path in Path(directory).rglob("*"):
        if path.is_file():
            files.append(str(path))

    return files

@mcp.tool()
def read_file(file_path: str):
    """
    Read file content
    """

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    return content

@mcp.tool()
def write_file(file_path: str, content: str):
    """
    Write Content to file
    """
    
    with open(file_path, "w", encoding='utf-8') as f:
        f.write(content)
    return {"success": True}

mcp.tool()(clone_repo)
    
@mcp.tool()
def git_status(repo_path: str):

    repo = Repo(repo_path)

    return repo.git.status()

if __name__ == "__main__":
    mcp.run()