import nltk
from nltk.chat.util import Chat, reflections

# Download required data (run once)
nltk.download('punkt')

# Define chatbot pairs (patterns and responses)
pairs = [
    [
        r"hi|hello|hey",
        ["Hello! How can I help you today?", "Hi there! What can I do for you?"]
    ],
    [
        r"what is your name?",
        ["I am an AI chatbot created using NLP.",]
    ],
    [
        r"how are you?",
        ["I'm doing great! How about you?",]
    ],
    [
        r"sorry (.*)",
        ["No problem!", "It's okay, don't worry."]
    ],
    [
        r"i am (.*)",
        ["Nice to meet you %1!",]
    ],
    [
        r"what can you do?",
        ["I can answer basic questions and chat with you!"]
    ],
    [
        r"quit",
        ["Bye! Have a great day 😊"]
    ],
]

# Create chatbot
chatbot = Chat(pairs, reflections)

# Start conversation
print("🤖 AI Chatbot (type 'quit' to exit)\n")
chatbot.converse()