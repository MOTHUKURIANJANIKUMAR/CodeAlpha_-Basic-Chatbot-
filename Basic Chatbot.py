def chatbot():
    print("Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == ("hello"):
            print("Hi! How can i help you today?")
        elif user == ("how are you"):
            print("I'm fine, thanks! What about you?")
        elif user == ("what is your name"):
            print("My name is ChatBot,your friendly rule-based assistant!")
        elif user == ("bye"):
            print("Goodbye!Have a nice day")
            break
        else:
            print("Sorry, I don't understand that.")

# Run the chatbot
chatbot()