
from fastapi import FastAPI
from backend.routes.ai import router as ai_router
from backend.routes.upload import router as upload_router

app = FastAPI(
    title="InsightFlow",
    description="AI-powered Data Analytics Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to InsightFlow!",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


app.include_router(upload_router)

app.include_router(ai_router)
