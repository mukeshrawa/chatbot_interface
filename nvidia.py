
from openai import OpenAI
from config import Nvidia_API_KEY, Nvidia_Chat_Model


# Create NVIDIA API client
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=Nvidia_API_KEY
)

# System instruction
PROMPT = {
    "role": "system",
    "content": "You are a helpful AI assistant. Answer clearly and accurately."
}

# NVIDIA conversation history
nvidia_history = []

def get_nvidia_response(user_message):

    nvidia_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Keep only the latest 20 messages
    recent_history = nvidia_history[-20:]

    # Prepare conversation messages
    messages = [PROMPT] + recent_history

    # Send request to NVIDIA
    response = client.chat.completions.create(
        model=Nvidia_Chat_Model,
        messages=messages
    )

    # Extract AI response
    ai_message = response.choices[0].message.content

    nvidia_history.append({
        "role": "assistant",
        "content": ai_message
    })

    return ai_message

def clear_nvidia_conversation():
    nvidia_history.clear()