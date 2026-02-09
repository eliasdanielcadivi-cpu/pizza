# To run this code you need to install the following dependencies:
# pip install google-generativeai

import os
import google.generativeai as genai

def generate():
    genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

    model = genai.GenerativeModel('models/gemini-2.5-flash')
    
    # NOTE: The conversation history from the original script is very long and complex.
    # For this test, I will use a simplified history to ensure the API call works.
    # The full history can cause issues or unexpected behavior in a simple test.
    chat = model.start_chat(history=[
        {
            "role": "user",
            "parts": ["Hola"]
        },
        {
            "role": "model",
            "parts": ["¡Hola! Soy un modelo de lenguaje grande, entrenado por Google."]
        },
    ])

    response = chat.send_message("¿Puedes escribir un poema corto sobre la programación?", stream=True)

    for chunk in response:
        print(chunk.text, end="")
    print() # for a newline at the end

if __name__ == "__main__":
    generate()
