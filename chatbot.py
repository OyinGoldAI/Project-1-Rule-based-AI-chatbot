print("welcome to marginAI chatbot")
from datetime import datetime
while True:
    user = input("You: ").lower()
    if user =="hello" or user == "hi":
        print("MarginAI: Hello!, How can i help you")
    elif user == "how are you":
        print("MarginAI: i am fine,thank you for asking!")
    elif user == "what is your name":
        print("MarginAI: i am a Rule-Based AI chatbot.")
    elif user == "who created you":
        print("MarginAI: i was created by Yusuf for Decodelabs project 1.")
    elif user == "date":
        today = datetime.now(). strftime("%d-%m-%y")
        print(f"MarginAI: Today's date is {today}")
    elif user == "bye" or user == "exit":
        print("MarginAI: Goodbye! Have a nice day.")
        break

    else:
        print("MarginAI: Sorry, i don't understand that.")
        
    
