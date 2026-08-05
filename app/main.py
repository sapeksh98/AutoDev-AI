from fastapi import FastAPI

from app.api.execute import router as execute_router

app = FastAPI(
    title="CodeForge AI",
    version="1.0.0"
)

app.include_router(execute_router)


@app.get("/")
def root():
    return {
        "message": "CodeForge AI Running 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }