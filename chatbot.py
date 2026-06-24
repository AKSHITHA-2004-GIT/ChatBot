print("===== Rule-Based AI Chatbot =====")
print("Type 'bye' to exit the chatbot")

while True:

    user = input("You: ").lower()

    # Greetings
    if user == "hi" or user == "hello":
        print("Bot: Hello! How can I help you?")

    # Asking about bot
    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    # Asking name
    elif user == "what is your name":
        print("Bot: My name is DecodeBot.")

    # Asking time
    elif user == "time":
        print("Bot: I cannot show real time now.")

    # Help command
    elif user == "help":
        print("Bot: You can ask greetings, my name, or say bye.")

    # Exit condition
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    # Default response
    else:
        print("Bot: Sorry, I don't understand that.")