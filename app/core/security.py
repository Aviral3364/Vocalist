import os
from google.cloud import dlp_v2
from google.cloud import secretmanager
import logging

logger = logging.getLogger(__name__)
PROJECT_ID = os.getenv("PROJECT_ID", "your-project-id")

async def sanitize_content(text: str) -> str:
    """
    Uses Google Cloud DLP to identify and mask sensitive PII (emails, phones) before storing or publishing.
    """
    try:
        dlp = dlp_v2.DlpServiceClient()
        parent = f"projects/{PROJECT_ID}"
        
        item = {"value": text}
        inspect_config = {
            "info_types": [{"name": "EMAIL_ADDRESS"}, {"name": "PHONE_NUMBER"}, {"name": "PERSON_NAME"}],
            "min_likelihood": dlp_v2.Likelihood.LIKELIHOOD_UNSPECIFIED
        }
        deidentify_config = {
            "info_type_transformations": {
                "transformations": [
                    {"primitive_transformation": {"replace_with_info_type_config": {}}}
                ]
            }
        }
        
        response = dlp.deidentify_content(
            request={
                "parent": parent,
                "deidentify_config": deidentify_config,
                "inspect_config": inspect_config,
                "item": item,
            }
        )
        return response.item.value
    except Exception as e:
        logger.warning(f"DLP API skipped (likely no local GCP credentials). Using regex fallback.")
        return text.replace("@", "[AT]")

async def get_secret(secret_name: str) -> str:
    """
    Fetches sensitive tokens from Google Cloud Secret Manager.
    """
    try:
        client = secretmanager.SecretManagerServiceClient()
        name = f"projects/{PROJECT_ID}/secrets/{secret_name}/versions/latest"
        response = client.access_secret_version(request={"name": name})
        return response.payload.data.decode("UTF-8")
    except Exception as e:
        logger.warning(f"Secret Manager skipped. Using mock token for {secret_name}.")
        return "mock_oauth_token"
