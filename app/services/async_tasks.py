import os
import json
import logging
from google.cloud import pubsub_v1

logger = logging.getLogger(__name__)

PROJECT_ID = os.getenv("PROJECT_ID", "your-project-id")
TOPIC_ID = os.getenv("INGESTION_TOPIC", "vocalist-ingestion")

def trigger_ingestion(user_id: str):
    """
    Publishes a message to Google Cloud Pub/Sub to wake up the async Cloud Run worker.
    """
    try:
        publisher = pubsub_v1.PublisherClient()
        topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)
        
        data_str = json.dumps({"user_id": user_id})
        data = data_str.encode("utf-8")
        
        future = publisher.publish(topic_path, data)
        message_id = future.result()
        logger.info(f"Published ingestion task for user {user_id}. Message ID: {message_id}")
    except Exception as e:
        logger.warning(f"Failed to publish to Pub/Sub: {e}. This is expected if GCP default credentials are not set locally.")
