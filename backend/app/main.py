from fastapi import FastAPI

from app.api.analyze import router as analyze_router


app = FastAPI(
    title="QA Guardian AI",
    description="AI-powered QA Engineering Platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to QA Guardian AI 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


app.include_router(analyze_router)
