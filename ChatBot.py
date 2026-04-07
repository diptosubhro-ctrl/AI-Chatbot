# AI Study Assistant Chatbot
# Unique GitHub Project

import random
from datetime import datetime

# Study ideas list
study_ideas = [
    "Study in short sessions of 25-30 minutes.",
    "Revise your notes at least once daily.",
    "Practice previous year questions.",
    "Avoid distractions while studying.",
    "Prepare short notes for quick revision."
]

# Inspirational quotes
inspirational_quotes = [
    "Success comes to those who never give up.",
    "Small progress every day leads to big results.",
    "Believe in yourself and keep learning.",
    "Hard work beats talent when talent doesn't work hard."
]

def chatbot():
    print(" AI Study Assistant Chatbot")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        # Greetings
        if user_input in ["hi", "hello", "hey"]:
            print(" Hello! I am your Study Assistant.")

        # Study ideas
        elif "study idea" in user_input:
            idea = random.choice(study_ideas)
            print(" Study Idea:", idea)

        # Motivation
        elif "motivate" in user_input:
            quote = random.choice(inspirational_quotes)
            print(" Motivation:", quote)

        # Time
        elif "time" in user_input:
            current_time = datetime.now().strftime("%H:%M:%S")
            print(" Current Time:", current_time)

        # Date
        elif "date" in user_input:
            current_date = datetime.now().strftime("%d-%m-%Y")
            print(" Today's Date:", current_date)

        # Simple Math Solver
        elif "calculate" in user_input:
            try:
                expression = input("Enter math expression: ")
                result = eval(expression)
                print(" Result:", result)
            except:
                print(" Invalid expression.")

        # Subject help
        elif "data structure" in user_input:
            print(" Data Structures organize data efficiently.")

        elif "algorithm" in user_input:
            print(" An algorithm is a step-by-step procedure to solve a problem.")

        # Exit
        elif user_input == "bye":
            print(" Goodbye! Keep studying and stay motivated!")
            break

        else:
            print(" I don't understand. Try asking for study tips or calculation.")

# Run chatbot
chatbot()