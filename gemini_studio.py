from google import genai
from config import Gemini_API_KEY, Gemini_Chat_Model


client = genai.Client(api_key=Gemini_API_KEY)

previous_interaction_id = None

def get_gemini_response(user_message):

    global previous_interaction_id

    # Continue the previous Gemini conversation, if one exists
    interaction = client.interactions.create(
        model=Gemini_Chat_Model,
        input=user_message,
        previous_interaction_id=previous_interaction_id,
    )

    # Save the interaction ID for the next message
    previous_interaction_id = interaction.id

    return interaction.output_text

def clear_gemini_converstation():
    global previous_interaction_id
    previous_interaction_id = None

