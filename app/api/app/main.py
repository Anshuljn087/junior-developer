from fastapi import FastAPI
from app.routes.repo import router as repo_router
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(repo_router, prefix="/repo")

@app.get("/")
def health():
    return {
        "message": "AI Engineer Backend Running"
    }