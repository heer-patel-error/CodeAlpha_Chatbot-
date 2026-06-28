
# ==========================================
# SMART PYTHON CHATBOT (GUI VERSION)
# Part 1
# ==========================================

import random
from datetime import datetime

# -------------------------------
# Help Menu
# -------------------------------
def help_menu():

    return """
📋 AVAILABLE COMMANDS

👋 hello
😊 hi
😄 how are you
🤖 your name
🕒 time
📅 date
😂 joke
💪 motivate me
🧮 calculator
🎲 roll dice
🪙 coin toss
📖 fact
❤️ thank you
👋 bye
"""

# -------------------------------
# Calculator
# -------------------------------
def calculator(expression):

    try:

        answer = eval(expression)

        return f"🧮 Answer : {answer}"

    except:

        return "❌ Invalid Expression"


# -------------------------------
# Random Joke
# -------------------------------
def joke():

    jokes = [

        "😂 Why don't programmers like nature? It has too many bugs!",

        "🤣 Why was the computer cold? It left its Windows open!",

        "😂 Why do Java developers wear glasses? Because they don't C#!",

        "🤣 Why did the Python programmer smile? Because life has no semicolons!",

        "😂 Debugging is like being a detective in a crime movie where you're also the murderer."

    ]

    return random.choice(jokes)


# -------------------------------
# Motivation
# -------------------------------
def motivate():

    quotes = [

        "💪 Believe in yourself!",

        "🚀 Every expert was once a beginner.",

        "🌟 Never stop learning.",

        "🔥 Success comes from consistency.",

        "😊 Dream Big, Work Hard!",

        "🏆 Success begins with self-confidence."

    ]

    return random.choice(quotes)


# -------------------------------
# Dice
# -------------------------------
def dice():

    return f"🎲 You rolled : {random.randint(1,6)}"


# -------------------------------
# Coin Toss
# -------------------------------
def coin():

    return "🪙 " + random.choice(["Heads", "Tails"])


# -------------------------------
# Fun Facts
# -------------------------------
def fact():

    facts = [

        "🐙 Octopus has three hearts.",

        "🍯 Honey never spoils.",

        "🦒 Giraffes sleep only about 30 minutes a day.",

        "🐧 Penguins can't fly but are excellent swimmers.",

        "🌍 Earth is the only known planet with life.",

        "🧠 Your brain uses about 20% of your body's energy."

    ]

    return random.choice(facts)

# -------------------------------
# Main Response Function
# -------------------------------
def get_response(user):

    user = user.lower().strip()

    # Greetings
    if user == "hello":
        return "👋 Hello! Nice to meet you."

    elif user == "hi":
        return "😊 Hi! How are you today?"

    elif user == "good morning":
        return "🌞 Good Morning! Have a wonderful day."

    elif user == "good afternoon":
        return "☀️ Good Afternoon!"

    elif user == "good evening":
        return "🌙 Good Evening!"

    elif user == "how are you":
        return "😄 I'm doing great! Thanks for asking."

    elif user == "your name":
        return "🤖 My name is Smart Python ChatBot."

    # Date & Time
    elif user == "time":
        return "🕒 " + datetime.now().strftime("%I:%M:%S %p")

    elif user == "date":
        return "📅 " + datetime.now().strftime("%d-%m-%Y")

    # Features
    elif user == "joke":
        return joke()

    elif user == "motivate me":
        return motivate()

    elif user == "roll dice":
        return dice()

    elif user == "coin toss":
        return coin()

    elif user == "fact":
        return fact()

    elif user == "help":
        return help_menu()

    elif user == "thank you":
        return "❤️ You're Welcome! Happy to help."

    elif user == "bye":
        return "👋 Goodbye! Have a Wonderful Day."

    # Calculator
    elif user.startswith("calc "):

        expression = user.replace("calc ", "")

        return calculator(expression)

    # Random Responses
    else:

        replies = [

            "🤔 Sorry, I didn't understand that.",

            "😊 Please type 'help' to see commands.",

            "💬 Can you ask something else?",

            "🤖 I'm still learning new things!",

            "✨ Try another command."

        ]

        return random.choice(replies)


