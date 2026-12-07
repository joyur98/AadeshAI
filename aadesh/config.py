import os
from dotenv import load_dotenv

load_dotenv()

WAKE_WORD = os.getenv("WAKE_WORD", "aadesh").lower()
LANGUAGE = os.getenv("LANGUAGE", "en-US")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# commands that can break stuff, we ask before running these
NEEDS_CONFIRM = {"shutdown", "restart"}
