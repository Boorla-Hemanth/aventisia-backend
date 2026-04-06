from fastapi import FastAPI
from app.routes.github import router as github_router

app = FastAPI(title="GitHub Cloud Connector")

app.include_router(github_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "GitHub Connector API Running"}
