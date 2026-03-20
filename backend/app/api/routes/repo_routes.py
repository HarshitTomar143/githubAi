from fastapi import APIRouter
from app.api.schemas.repo_schema import RepoRequest
from app.services.repo_service import load_repository

router = APIRouter()

@router.post("/load")
def load_repo(data: RepoRequest):
    result = load_repository(data.repo_url)

    return result