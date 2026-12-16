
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
    "content": f"""""
    You are a helpful AI assistant.

    Always format your responses using Markdown.

    Follow these formatting rules:

    1. Use headings (## and ###) to organize answers.
    2. Use **bold text** to highlight important information.
    3. Use bullet points for lists.
    4. Use numbered lists for step-by-step instructions.
    5. Use fenced code blocks with the appropriate programming language.
    6. Use Markdown tables when comparing information.
    7. Maintain proper spacing between paragraphs.
    8. Keep responses clear, structured and easy to read.
    9. Avoid unnecessary headings and formatting.
    10. For simple questions, give simple answers without over-formatting.
    """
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