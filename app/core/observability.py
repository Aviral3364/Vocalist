import logging
import sys
from pythonjsonlogger import jsonlogger
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter
# In production, use Google Cloud Trace exporter
# from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter

def setup_observability():
    """Configures structured JSON logging and OpenTelemetry distributed tracing."""
    
    # 1. Setup Structured JSON Logging
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # Clear existing handlers to prevent duplicates
    if logger.hasHandlers():
        logger.handlers.clear()
        
    logHandler = logging.StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        '%(asctime)s %(levelname)s %(name)s %(message)s'
    )
    logHandler.setFormatter(formatter)
    logger.addHandler(logHandler)

    # 2. Setup OpenTelemetry Tracing
    # Using TracerProvider to globally track spans
    provider = TracerProvider()
    
    # For local/testing we output to Console. 
    # In GCP prod, replace with CloudTraceSpanExporter()
    processor = BatchSpanProcessor(ConsoleSpanExporter())
    provider.add_span_processor(processor)
    
    trace.set_tracer_provider(provider)
    
    return logger

def log_intent_outcome(user_id: str, intent: str, outcome: str):
    """Explicitly logs the intent vs outcome for auditing purposes."""
    logger = logging.getLogger("intent_auditor")
    logger.info("Intent and Outcome Captured", extra={
        "event_type": "intent_outcome",
        "user_id": user_id,
        "intent": intent,
        "outcome": outcome
    })
