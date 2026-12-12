
from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="FloraAI Plant Disease Detection API",
    description="Deep learning plant disease classification service",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api/v1",
    tags=["Plant Detection"]
)


@app.get("/")
def home():
    return {
        "message": "FloraAI API is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
