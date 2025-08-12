print("Hello! I'm ChatBot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()  
    
    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello! How can I help you today?")
        
    elif "your name" in user_input:
        print("Bot: I’m a simple chatbot created with Python!")
        
    elif "how are you" in user_input:
        print("Bot: I’m doing great! Thanks for asking. How about you?")
        
    elif "bye" in user_input:
        print("Bot: Goodbye! Have a great day!")
        break
        
    elif "weather" in user_input:
        print("Bot: I can't check live weather yet, but I hope it's sunny where you are!")
        
    else:
        print("Bot: Sorry, I don’t understand that.")
