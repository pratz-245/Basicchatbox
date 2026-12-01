print("BASIC CHATBOT")
print("Hello! I am a simple chatbot.")
print("You can chat with me.")
print("Type 'bye' to end the conversation.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "hello" or user == "hi" or user == "hey":
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you" or user == "how are you?":
        print("Bot: I am doing great! How about you?")

    elif user == "what is your name" or user == "what's your name":
        print("Bot: My name is Python Chatbot.")

    elif user == "who are you":
        print("Bot: I am a simple chatbot made using Python.")

    elif user == "good morning":
        print("Bot: Good morning! Have a wonderful day.")

    elif user == "good afternoon":
        print("Bot: Good afternoon! Hope you are having a good day.")

    elif user == "good evening":
        print("Bot: Good evening! How can I help you?")

    elif user == "what is python":
        print("Bot: Python is a beginner-friendly programming language.")

    elif user == "thank you" or user == "thanks":
        print("Bot: You're welcome!")

    elif user == "what can you do":
        print("Bot: I can answer some basic questions and chat with you.")

    elif user == "how old are you":
        print("Bot: I don't have an age. I am just a computer program.")

    elif user == "what is your favourite colour":
        print("Bot: I like blue. It is a peaceful colour!")

    elif user == "who created you":
        print("Bot: I was created using Python programming.")

    elif user == "bye" or user == "exit" or user == "quit":
        print("Bot: Goodbye! Have a nice day.")
        break

    elif user == "":
        print("Bot: Please type something.")

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Try asking me something simple.")

    print()
