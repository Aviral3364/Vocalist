import os
from dotenv import load_dotenv

# Load environment variables from .env file
# The Google ADK will automatically pick up GEMINI_API_KEY from the environment
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY not found in the environment or .env file.")
