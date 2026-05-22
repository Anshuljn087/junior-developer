from fastapi import APIRouter
from pydantic import BaseModel
from app.services.repo_service import clone_repo

router = APIRouter()

class RepoRequest(BaseModel):
    repo_url: str
    
@router.post("/clone")
def clone_repository(body: RepoRequest):
    """
    Clone a git repository
    """

    repo_url = body.repo_url

    # Call the clone_repo tool
    result = clone_repo(repo_url)

    return result