from fastapi import APIRouter, HTTPException
from app.github_service import (
    get_repositories,
    create_issue,
    list_issues,
    get_commits
)

router = APIRouter()

@router.get("/repos/{username}")
def fetch_repos(username: str):
    data, status = get_repositories(username)
    if status != 200:
        raise HTTPException(status_code=status, detail=data)
    return data

@router.post("/create-issue")
def create_issue_api(owner: str, repo: str, title: str, body: str):
    data, status = create_issue(owner, repo, title, body)
    if status not in [200, 201]:
        raise HTTPException(status_code=status, detail=data)
    return data

@router.get("/list-issues/{owner}/{repo}")
def fetch_issues(owner: str, repo: str):
    data, status = list_issues(owner, repo)
    if status != 200:
        raise HTTPException(status_code=status, detail=data)
    return data

@router.get("/commits/{owner}/{repo}")
def fetch_commits(owner: str, repo: str):
    data, status = get_commits(owner, repo)
    if status != 200:
        raise HTTPException(status_code=status, detail=data)
    return data
