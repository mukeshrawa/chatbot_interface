from flask import Flask, render_template, request, jsonify
from config import SECRET_KEY
from chat import get_user_message, clear_conversation
from gemini_studio import get_gemini_response, clear_gemini_converstation
from nvidia import get_nvidia_response, clear_nvidia_conversation
from extract_text import extract_text_from_pdf
from rag import save_chunks, search_chunks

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
        pdf_mode = data.get("pdf_mode")

        print("pdf_mode", pdf_mode)
        answer = None

        # Validate message
        if not user_message:
            return jsonify({"error": "Please enter a message"}), 400

        if pdf_mode:
            # Search relevant PDF chunks
            results = search_chunks(user_message)

            # Extract PDF content
            context = ""

            for text in results["documents"][0]:
                context += text + "\n\n"

            # Prepare prompt
            user_message = f"""
            Answer the question using the following PDF content.

            PDF Content:
            {context}

            User Question:
            {user_message}

            If the answer is not available in the PDF content,
            tell the user that the information is not available
            in the uploaded PDF.
            """

        if selected_model == "groq":
            # Get response from chat.py
            answer = get_user_message(user_message)

        elif selected_model == "gemini":
            # Get response from gemini_studio.py
            answer = get_gemini_response(user_message)

        elif selected_model == "nvidia":
            # Get response from nvidia.py
            answer = get_nvidia_response(user_message) 
        
        # Return AI response
        return jsonify({"message": answer})

    except Exception as e:
        app.logger.exception("Chat request failed")
        return jsonify({"error": "Unable to generate a response. Please try again."}), 500


@app.route("/upload-pdf", methods=["POST"])
def uploadFiles():

    if "pdf" not in request.files:
        return jsonify({"error": "No PDF file selected"}), 400

    pdf_file = request.files["pdf"]

    if not pdf_file.filename:
        return jsonify({"error": "Please select a PDF"}), 400

    if not pdf_file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    pdf_bytes = pdf_file.read()

    if not pdf_bytes:
        return jsonify({"error": "The uploaded file is empty"}), 400

    try:

        fileChunks = extract_text_from_pdf(pdf_bytes, pdf_file.filename) 
        
        total_chunks = save_chunks(fileChunks)

        print("Total chunks saved:", total_chunks)
    
        return jsonify({
            "message": "PDF text extracted successfully",
            "filename": pdf_file.filename,
            "result": "SUCCESS"
        })

    except Exception as error:
        return jsonify({"error": "Unable to read this PDF"}), 400



# Clear chat API
@app.route("/clear", methods=["POST"])
def clear_chat():
    clear_conversation()
    clear_gemini_converstation()
    clear_nvidia_conversation()
    return jsonify({"message": "Conversation cleared"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)