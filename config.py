import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read API key
SECRET_KEY = os.getenv("secert_key")
GROQ_API_KEY = os.getenv("groq_key")
Gemini_API_KEY = os.getenv("gemini_key")
Nvidia_API_KEY = os.getenv("nvidia_key")

# Select the model
GROQ_Chat_Model = "openai/gpt-oss-20b"
Gemini_Chat_Model = "gemini-3.5-flash-lite"
Nvidia_Chat_Model = "nvidia/nemotron-3-ultra-550b-a55b"
NVIDIA_EMBEDDING_MODEL="nvidia/nemotron-3.5-embed-1b"

# Validate required configuration
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY is missing in .env")

if not Gemini_API_KEY:
    raise ValueError("Gemini_API_KEY is missing in .env")

if not Nvidia_API_KEY:
    raise ValueError("Nvidia_API_KEY is missing in .env")

if not GROQ_Chat_Model:
    raise ValueError("Please provide the GROQ llm model")

if not Gemini_Chat_Model:
    raise ValueError("Please provide the gemini llm model")

if not Nvidia_Chat_Model:
    raise ValueError("Please provide the nvidia llm model")