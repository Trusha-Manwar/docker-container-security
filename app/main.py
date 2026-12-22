from fastapi import FastAPI

app = FastAPI(
    title="Docker Secure API",
    description="Production Docker & Container Security Project",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Docker Secure API is running!",
        "status": "success"
    }

@app.get("/healthz")
def health_check():
    return {"status": "healthy"}

@app.get("/info")
def project_info():
    return {
        "project_id": "CD-001",
        "project_name": "Production Docker & Container Security",
        "technology": ["Python", "FastAPI", "Docker"]
    }
