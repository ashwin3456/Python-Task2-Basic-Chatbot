def basic_chatbot():
    print("=== Simple Chatbot ===")
    print("Type 'bye' to exit.\n")

    responses = {
        "hello": "Hello! How can I assist you today?",
        "hi": "Hi there!",
        "how are you": "I'm fine, thanks for asking!",
        "bye": "Goodbye! Have a great day!"
    }

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in responses:
            print("Bot:", responses[user_input])
            if user_input == "bye":
                break
        else:
            print("Bot: Sorry, I didn’t understand that.")

# Run chatbot
basic_chatbot()
