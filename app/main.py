from fastapi import FastAPI
from app.api.endpoints import router as api_router

app = FastAPI(
    title="Vocalist API",
    description="LinkedIn style-mirroring agent with Human-in-the-Loop publishing and multi-agent drafting.",
    version="1.0.0"
)

# Include the endpoints router
app.include_router(api_router)

@app.get("/health")
def health_check():
    """
    Basic health check endpoint for Cloud Run.
    """
    return {"status": "healthy"}
