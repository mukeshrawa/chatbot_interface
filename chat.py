from groq import Groq
from config import GROQ_API_KEY, GROQ_Chat_Model

# Create Groq client
client = Groq(api_key=GROQ_API_KEY)

# instruction for our chatbot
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






