print("Chatbot: Hello! I am your friendly chatbot.")
print("Type 'bye' anytime to exit. \n")

while True:
    # Take user input
    user_input = input("You: ").strip().lower()

    # Exit condition
    if user_input == "bye":
        print("Chatbot: Goodbye! Have a nice day!")
        break
    # Simple if-else rules
    elif user_input in ["hi", "hello", "hey"]:
        print("Chatbot: Hello! How can I help you today?")

    elif "how are you" in user_input:
        print("Chatbot: I'm doing great! How about you?")

    elif user_input in ["i am fine", "fine", "good", "great"]:
        print("Chatbot: That's wonderful to hear!")

    elif "your name" in user_input:
        print("Chatbot: My name is PyBot, your Python chatbot assistant.")

    elif "time" in user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"Chatbot: The current time is {current_time}.")

    elif "weather" in user_input:
        print("Chatbot: I can't check live weather yet, but it's always sunny in my world!")
    else:
        print("Chatbot: Sorry, I don't understand that. Can you rephrase?")