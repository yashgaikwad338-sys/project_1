import time

print("🤖 AI CHATBOT — by Your Name")
print("Type 'bye' to exit\n")

responses = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! What can I do for you?",
    "how are you": "I'm just a program, but I'm doing great! 😄",
    "your name": "I'm a Python AI Chatbot created to assist you.",
    "help": "Sure! You can ask me about career, programming, Python, or anything.",
    "python": "Python is a powerful programming language used for AI and development.",
    "career": "Choose a field you enjoy — Web Dev, AI, Cyber Security, Cloud, Data Science are trending.",
    "thanks": "You're welcome! Happy to help 😊",
}

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Chatbot: Goodbye! Have a great day 😊")
        break

    found = False
    for key in responses:
        if key in user:
            print("Chatbot:", responses[key])
            found = True
            break

    if not found:
        print("Chatbot: I'm not sure about that yet, but I'm learning!")
    
    time.sleep(0.5)
