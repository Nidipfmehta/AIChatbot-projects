# # Simple AI Chatbot - Movie Recommender
# # Save as chatbot.py and run: python chatbot.py

# import random

# # Some sample responses
# greetings = ["hello", "hi", "hey", "hola", "namaste"]
# greeting_responses = ["Hello!", "Hi there!", "Hey!", "Namaste!"]

# farewells = ["bye", "goodbye", "see you", "quit"]
# farewell_responses = ["Goodbye!", "See you later!", "Bye, take care!"]

# # Simple movie suggestions by genre
# movies = {
#     "action": ["Mad Max: Fury Road", "John Wick", "The Dark Knight"],
#     "comedy": ["The Mask", "Superbad", "The Hangover"],
#     "romance": ["Titanic", "The Notebook", "La La Land"],
#     "sci-fi": ["Interstellar", "Inception", "The Matrix"]
# }

# def chatbot_response(user_input):
#     user_input = user_input.lower()

#     # Greeting check
#     if any(word in user_input for word in greetings):
#         return random.choice(greeting_responses)

#     # Farewell check
#     if any(word in user_input for word in farewells):
#         return random.choice(farewell_responses)

#     # Genre-based recommendation
#     for genre in movies.keys():
#         if genre in user_input:
#             return f"You should watch {random.choice(movies[genre])}!"

#     return "I can recommend movies if you tell me a genre (e.g., action, comedy, romance, sci-fi)."

# # Chat loop
# print("🤖 MovieBot: Hello! I can recommend movies. Type 'quit' to exit.")
# while True:
#     user_text = input("You: ")
#     if "quit" in user_text.lower():
#         print("🤖 MovieBot:", random.choice(farewell_responses))
#         break
#     print("🤖 MovieBot:", chatbot_response(user_text))
import random
import datetime

# ---------------------------
# Data
# ---------------------------
greetings = ["hello", "hi", "hey", "hola", "namaste"]
greeting_responses = ["Hello!", "Hi there!", "Hey!", "Namaste!", "Hola amigo!"]

farewells = ["bye", "goodbye", "see you", "quit", "exit"]
farewell_responses = ["Goodbye!", "See you later!", "Bye, take care!", "Have a great day!"]

movies = {
    "action": ["Mad Max: Fury Road", "John Wick", "The Dark Knight", "Gladiator"],
    "comedy": ["The Mask", "Superbad", "The Hangover", "Step Brothers"],
    "romance": ["Titanic", "The Notebook", "La La Land", "Pride & Prejudice"],
    "sci-fi": ["Interstellar", "Inception", "The Matrix", "Blade Runner 2049"],
    "horror": ["The Conjuring", "Insidious", "Get Out", "A Quiet Place"]
}

jokes = [
    "Why don’t scientists trust atoms? Because they make up everything!",
    "Why was the math book sad? Because it had too many problems.",
    "Parallel lines have so much in common. It’s a shame they’ll never meet.",
    "Why don’t programmers like nature? Too many bugs!"
]

no_jokes = ["no jokes", "dont want jokes", "don't want jokes"]

# ---------------------------
# Chatbot Logic
# ---------------------------
def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # Greeting check
    if any(word in user_input for word in greetings):
        return random.choice(greeting_responses)

    # Farewell check
    if any(word in user_input for word in farewells):
        return random.choice(farewell_responses)

    # Movie recommendation by genre
    for genre in movies.keys():
        if genre in user_input:
            return f"You should watch '{random.choice(movies[genre])}' if you like {genre} movies!"

    # Telling a joke
    if "joke" in user_input and any(word in user_input for word in no_jokes):
        # return random.choice(jokes)
        return "I won't provide you any jokes."
    elif "joke" in user_input:
        return random.choice(jokes)

    # Name and personality
    if "your name" in user_input:
        return "I’m MovieBot, your friendly chatbot!"
    if "how are you" in user_input:
        return "I’m doing great, thanks for asking! How about you?"

    # Time
    if "time" in user_input:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}."

    # Date
    if "date" in user_input or "day" in user_input:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {today}."

    # Default fallback
    return "I’m not sure I understand 🤔. Try asking for a movie, a joke, or just say hi!"

# ---------------------------
# Chat Loop
# ---------------------------
print("🤖 MovieBot: Hello! I can recommend movies, tell jokes, or chat. Type 'quit' to exit.")
while True:
    user_text = input("You: ")
    if any(word in user_text.lower() for word in ["quit", "exit", "bye"]):
        print("🤖 MovieBot:", random.choice(farewell_responses))
        break
    print("🤖 MovieBot:", chatbot_response(user_text))
