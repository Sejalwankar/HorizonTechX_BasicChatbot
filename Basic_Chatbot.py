def chatbot_response(user_input):

    if user_input == "hello" or user_input == "hi":
       return "Hi! How can I help you?"
    
    elif user_input == "how are you":
       return "I'm fine, thanks! How are you?"
    
    elif user_input == "what is your name":
       return "I am a simple chatbot created using python."
    
    elif user_input == "what can you do":
       return "I can chat with you and answer basic questions."

    elif user_input == "who created you":
       return "I was created by Sejal as a part of an internship project ."
    
    elif user_input == "help":
       return "You can hello, ask how I am, or say bye to exit."
    elif user_input == "bye":
       return "Goodbye! Have a nice day."
     
    else:
       return "Sorry, I don't understand that."

print("Chatbot is running. Type 'bye' to exit.")

while True:
     user_input = input("You: ").lower()
     response = chatbot_response(user_input) 
     print("Bot:", response)

     if user_input == "bye":
        break
