import random

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return random.choice(["Hello!", "Hi there!", "Hey! 👋"])

    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! 😄"

    elif "your name" in user_input:
        return "I'm your AI chatbot 🤖"

    elif "bye" in user_input:
        return "Goodbye! Have a nice day 👋"

    elif "help" in user_input:
        return "You can ask me basic questions like greetings!"

    else:
        return "Sorry, I don't understand that 🤔"


print("🤖 AI Chatbot (type 'bye' to exit)")

while True:
    user = input("You: ")

    response = chatbot_response(user)
    print("Bot:", response)

    if "bye" in user.lower():
        break