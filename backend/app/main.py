from fastapi import FastAPI

app = FastAPI(
    title="Analysia API",
    description="AI-powered diagnostic analytics platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "application": "Analysia",
        "message": "AI-powered diagnostic analytics platform",
        "status": "success"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "Analysia API"
    }
