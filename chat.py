from groq import Groq
from config import GROQ_API_KEY, GROQ_Chat_Model

# Create Groq client
client = Groq(api_key=GROQ_API_KEY)

# instruction for our chatbot
PROMPT = {
    "role": "system",
    "content": "You are a helpful AI assistant. Answer clearly and accurately."
}

history = []

def get_user_message(user_message):

    history.append({
        "role": "user",
        "content": user_message
    })

    # Keep only the latest 20 messages
    recent_history = history[-20:]

    # Prepare messages for Groq
    message = [PROMPT] + recent_history

    # Send conversation to Groq
    response = client.chat.completions.create(
        model=GROQ_Chat_Model,
        messages=message
    )

    # Extract AI response
    ai_message = response.choices[0].message.content

    # Store AI response in conversation history
    history.append({
        "role": "assistant",
        "content": ai_message
    })

    return ai_message

def clear_conversation():
    # Remove conversation from memory
    history.clear()






