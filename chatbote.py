def chatbot():
    print("Hello! I'm ghanieBot. Type 'exit' to end the chat.\n") 
    
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    feelings = ["how are you"]
    questions = ["what is your name", "who are you"]
    
    while True
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("WisnuBot: Goodbye!")
            break

        elif user_input in greetings:
            print("WisnuBot: Hello there! How can I help you?")
        
        elif user_input in feelings :
            print("WisnuBot: Im fine")

        elif user_input in questions:
            print("My name is Mr Wisnu")

        else:
            print("WisnuBot: Sorry, I don't understand that yet ")


chatbot()
