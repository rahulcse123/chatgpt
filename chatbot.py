import random
import json
import nltk
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

# Load intents
with open("intents.json") as file:
    intents = json.load(file)

class Chatbot:
    def __init__(self):
        self.intents = intents

    def clean_text(self, text):
        tokens = nltk.word_tokenize(text.lower())
        return [lemmatizer.lemmatize(word) for word in tokens]

    def respond(self, message):
        message = message.lower()
        for intent in self.intents["intents"]:
            for pattern in intent["patterns"]:
                if pattern.lower() in message:
                    return random.choice(intent["responses"])
        return "Sorry, I didn’t understand that."
