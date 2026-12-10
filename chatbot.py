'''pip install transformers==4.41.2 torch==2.2.2 accelerate==0.30.1 numpy==1.26.4
AutoTokenizer : converts text into tokens the model understands
AutoModelForSeq2SeqLM : loads a sequence-to-sequence generation model for dialogue'''
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

'''model is an instance of the class AutoModelForSeq2SeqLM, which allows you to interact with your chosen language model.
tokenizer is an instance of the class AutoTokenizer, which optimizes your input and passes it to the language model efficiently. 
It does so by converting your text input to "tokens", which is how the model interprets the text.'''

model_name = "facebook/blenderbot-400M-distill"

# Load model (download on first run and reference local installation for subsequent runs)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

conversation_history = []

while True:
    # Keep only recent conversation
    conversation_history = conversation_history[-6:]
    history_string = "\n".join(conversation_history)

    input_text = input("> ")

    if input_text.lower() == "exit":
        break
        
    prompt = history_string + f"\nUser: {input_text}\nBot:"

    inputs = tokenizer(
    prompt,
    return_tensors="pt",
    truncation=True,
    max_length=512
)

    # Generate response
    outputs = model.generate(
        **inputs,
        max_new_tokens=60,
        no_repeat_ngram_size=3,
        repetition_penalty=1.3,
        do_sample=True,
        temperature=0.6,
        top_p=0.85
    )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True).strip()

    print("Bot:", response)

    # Save bot response
    conversation_history.append(f"User: {input_text}")
    conversation_history.append(f"Bot: {response}")

    print("conversation_history", conversation_history)  
