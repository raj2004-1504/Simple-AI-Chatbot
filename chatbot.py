import random
import re
import nltk
import spacy
from nltk.tokenize import word_tokenize

# Download NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

intents = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "good morning", "good evening"],
        "responses": [
            "Hi, how can I help you?",
            "Hello! Nice to meet you.",
            "Hey there!"
        ]
    },

    "how_are_you": {
        "patterns": ["how are you", "how are you doing"],
        "responses": [
            "I'm doing great!",
            "I am fine. Thanks for asking!"
        ]
    },

    "thanks": {
        "patterns": ["thanks", "thank you"],
        "responses": [
            "You're welcome!",
            "Glad to help!"
        ]
    },

    "goodbye": {
        "patterns": ["bye", "goodbye", "see you"],
        "responses": [
            "Goodbye!",
            "See you soon!",
            "Take care!"
        ]
    }
}

fallback_responses = [
    "Sorry, I didn't get that. Can you rephrase it?",
    "I'm not sure I understand.",
    "Can you say that differently?"
]

# -----------------------------
# Function to identify intent
# -----------------------------

def detect_intent(user_input):

    user_input = user_input.lower()

    # Tokenization using NLTK
    tokens = word_tokenize(user_input)

    # Regex cleaning
    cleaned_input = re.sub(r'[^a-zA-Z0-9\s]', '', user_input)

    # spaCy NLP processing
    doc = nlp(cleaned_input)

    # Named Entity Recognition
    entities = [(ent.text, ent.label_) for ent in doc.ents]

    if entities:
        print("Detected Entities:", entities)

    # Intent matching
    for intent, data in intents.items():
        for pattern in data["patterns"]:
            if pattern in cleaned_input:
                return random.choice(data["responses"])

    return random.choice(fallback_responses)

# -----------------------------
# Main chatbot loop
# -----------------------------

print("🤖 Chatbot is ready! Type 'quit' to exit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Bot: Goodbye!")
        break

    response = detect_intent(user_input)

    print("Bot:", response)