from flask import Flask, render_template, request, jsonify
from config import SECRET_KEY
from chat import get_user_message, clear_conversation
from gemini_studio import get_gemini_response, clear_gemini_converstation
from nvidia import get_nvidia_response, clear_nvidia_conversation

app = Flask(__name__)

# Configure Flask session
app.secret_key = SECRET_KEY

# Home page
@app.route("/")
def home():
    return render_template("home.html")


# Chat API
@app.route("/chat", methods=["POST"])
def chat():

    try:
        # Get message from frontend
        data = request.get_json()

        user_message = data.get("message", "").strip()
        selected_model = data.get("model")
        answer = None

        # Validate message
        if not user_message:
            return jsonify({"error": "Please enter a message"}), 400

        if selected_model == "groq":
            # Get response from chat.py
            answer = get_user_message(user_message)

        elif selected_model == "gemini":
            # Get response from gemini_studio.py
            answer = get_gemini_response(user_message)

        elif selected_model == "nvidia":
            # Get response from gemini_studio.py
            answer = get_nvidia_response(user_message)    
        
        # Return AI response
        return jsonify({"message": answer})

    except Exception as e:
        app.logger.exception("Chat request failed")
        return jsonify({"error": "Unable to generate a response. Please try again."}), 500


# Clear chat API
@app.route("/clear", methods=["POST"])
def clear_chat():
    clear_conversation()
    clear_gemini_converstation()
    clear_nvidia_conversation()
    return jsonify({"message": "Conversation cleared"})

if __name__ == "__main__":
    app.run(debug=True)