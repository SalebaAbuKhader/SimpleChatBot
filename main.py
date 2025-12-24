# simple chatbot 
import re

responses = {
    "hello": "Hi there! How can I help you today?",
    "how are you": "I'm just a bot, but I'm here to help you!",
    "bye": "Goodbye! Have a great day!",
    "default": "I'm not sure I understand. Can you rephrase that?"
}

def chatbot_response(user_input): 
   # Convert user input to lowercase for case-insensitive matching
   user_input = user_input.lower()

   # Check for keywords in user input
   for keyword in  responses : 
      if re.search(keyword, user_input):
         return responses[keyword]
     # If no keyword matches, return the default response
      else: 
        return responses["default"] 
# Main chat loop 
def  chatbot(): 
   print("Chatbot: Hello! Type 'bye' to exit.") 
   while True:
      user_input = input("You: ")
      if user_input.lower() == 'bye':
          print("Chatbot: Goodbye! Have a great day!")  
          break
      response =  chatbot_response(user_input) 
      print("Chatbot:", response)  
