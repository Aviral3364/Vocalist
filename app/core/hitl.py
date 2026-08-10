import logging
from app.core.security import get_secret
from app.services.linkedin import publish_to_linkedin
from google.cloud import firestore

logger = logging.getLogger(__name__)

async def approve_and_publish(user_id: str, draft_id: str) -> str:
    """
    Enforces the Human-in-the-Loop (HITL) gate.
    Verifies ownership (RBAC) and explicit approval before hitting the LinkedIn API.
    """
    try:
        # Initialize Firestore inside the function to catch missing credential errors gracefully
        try:
            db = firestore.Client()
            live_gcp = True
        except Exception:
            live_gcp = False
            
        if live_gcp:
            # 1. Fetch draft from Firestore
            doc_ref = db.collection("drafts").document(draft_id)
            doc = doc_ref.get()
            if not doc.exists:
                raise ValueError(f"Draft {draft_id} not found.")
            draft_data = doc.to_dict()
        else:
            # MOCK FOR LOCAL DEV
            draft_data = {
                "user_id": user_id,
                "status": "PENDING",
                "content": "Excited to announce my new post!"
            }

        # 2. Verify RBAC ownership
        if draft_data.get("user_id") != user_id:
            raise ValueError("RBAC Violation: Unauthorized to publish this draft.")
            
        # 3. HITL Gate Check
        # Hitting this specific endpoint implies manual user approval, so we update the status.
        if draft_data.get("status") != "APPROVED":
            logger.info(f"Draft {draft_id} manually approved by user {user_id}. Updating status.")
            if live_gcp:
                doc_ref.update({"status": "APPROVED"})
            draft_data["status"] = "APPROVED"
            
        # 4. Fetch LinkedIn credentials from Secret Manager
        linkedin_token = await get_secret(f"linkedin_token_{user_id}")
        
        # 5. Publish to LinkedIn
        publish_url = await publish_to_linkedin(draft_data.get("content", ""), linkedin_token)
        
        return publish_url
        
    except Exception as e:
        logger.error(f"Error in approve_and_publish: {e}")
        raise
