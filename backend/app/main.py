from fastapi import FastAPI

app = FastAPI()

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
