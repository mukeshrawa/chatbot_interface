import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read API key
SECRET_KEY = os.getenv("secert_key")
GROQ_API_KEY = os.getenv("groq_key")
Gemini_API_KEY = os.getenv("gemini_key")

# Select the model
GROQ_Chat_Model = "openai/gpt-oss-20b"
Gemini_Chat_Model = "gemini-3.5-flash-lite"

# Validate required configuration
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY is missing in .env")

if not GROQ_Chat_Model:
    raise ValueError("Please provide the GROQ llm model")

if not Gemini_Chat_Model:
    raise ValueError("Please provide the gemini llm model")