from fastapi import FastAPI
from app.api.routes.repo_routes import router as repo_routes

app =FastAPI()

@app.get("/")
def root():
    return "The server is running on port 8000🚀"

@app.get("/health")
def health():
    return "All okay"

app.include_router(repo_routes, prefix="/repo")