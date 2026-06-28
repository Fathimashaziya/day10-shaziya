import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create model
model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# Questions
questions = [
    "What is 17 multiplied by 38, then divided by 4? Show your working.",
    "What is the square root of 1764?",
    "What day of the week is 15 August 2047?"
]

# Ask questions
for question in questions:

    response = model.generate_content(
        question
    )

    print("\nQ:", question)
    print("A:", response.text)

    print("-" * 60)