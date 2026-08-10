from fastapi import FastAPI
from app.api.endpoints import router as api_router
from app.core.observability import setup_observability
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

# Initialize JSON logging and Tracing Provider
setup_observability()

app = FastAPI(
    title="Vocalist API",
    description="LinkedIn style-mirroring agent with Human-in-the-Loop publishing and multi-agent drafting.",
    version="1.0.0"
)

# Instrument the FastAPI app for OpenTelemetry Distributed Tracing
FastAPIInstrumentor.instrument_app(app)

# Include the endpoints router
app.include_router(api_router)

@app.get("/health")
def health_check():
    """
    Basic health check endpoint for Cloud Run.
    """
    return {"status": "healthy"}
