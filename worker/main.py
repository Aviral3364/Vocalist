import base64
import json
import logging
import re
from fastapi import FastAPI, Request, BackgroundTasks
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from app.services.memory import memory_bank

logger = logging.getLogger(__name__)

app = FastAPI(title="Vocalist Async Worker")

analyzer_agent = Agent(
    name="analyzer",
    model="gemini-2.0-pro",
    description="Analyzes LinkedIn posts to extract user characteristics.",
    instruction="""You are a linguistic analyst. Read the provided LinkedIn posts and output a raw JSON dictionary (no markdown blocks) containing two keys: 
'tone' (a string describing the exact tone) and 'vocabulary_preferences' (a list of 5 frequently used or stylistic words)."""
)

async def process_ingestion(user_id: str):
    logger.info(f"Worker processing ingestion for {user_id}")
    
    # 1. Fetch missing posts
    # TODO in final step: Replace this with the actual LinkedIn API fetch
    recent_posts = [
        "Excited to announce our new AI product! Scaling agentic workflows is the future.",
        "Reflecting on innovation in the enterprise space today. We must build robust systems."
    ]
    posts_text = "\n\n---\n\n".join(recent_posts)
    
    # 2. Analyze Voice, Tone, Style, Characteristics using ADK
    runner = InMemoryRunner()
    response = await runner.run(analyzer_agent, f"Analyze these posts:\n{posts_text}")
    
    # 3. Parse JSON from response
    try:
        response_text = str(response).strip()
        # Clean up any potential markdown formatting the LLM might have added
        if response_text.startswith("```json"):
            response_text = response_text[7:-3].strip()
            
        characteristics = json.loads(response_text)
    except Exception as e:
        logger.error(f"Failed to parse ADK response: {e}")
        characteristics = {"tone": "professional", "vocabulary_preferences": ["innovation", "scaling"]}
    
    # 4. Store Characteristics & Posts in Vertex AI Memory Bank (RBAC secured)
    await memory_bank.save_user_style(user_id, characteristics)
    logger.info(f"Ingestion complete for {user_id}. Style saved.")

@app.post("/pubsub/push")
async def handle_pubsub(request: Request, background_tasks: BackgroundTasks):
    """
    Cloud Run endpoint for Pub/Sub push subscriptions.
    """
    envelope = await request.json()
    if not envelope:
        return {"status": "Bad Request"}
        
    pubsub_message = envelope.get("message")
    if isinstance(pubsub_message, dict) and "data" in pubsub_message:
        # Decode base64 payload
        data_str = base64.b64decode(pubsub_message["data"]).decode("utf-8").strip()
        data_json = json.loads(data_str)
        user_id = data_json.get("user_id")
        
        if user_id:
            # Execute the heavy lifting in a background task so Cloud Run can immediately acknowledge the Pub/Sub message
            background_tasks.add_task(process_ingestion, user_id)
            return {"status": "success"}
            
    return {"status": "ignored"}
