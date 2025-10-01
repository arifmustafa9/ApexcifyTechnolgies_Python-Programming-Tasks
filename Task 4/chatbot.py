
import random
import datetime

responses = {
    "hello": ["Hi there!", "Hello! How can I help you?", "Hey! Nice to see you."],
    "how are you": ["I'm doing great, thanks!", "I'm fine, how about you?", "All good here!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"],
    "thanks": ["You're welcome!", "No problem!", "Glad I could help!"],
    "time": ["The current time is " + datetime.datetime.now().strftime("%H:%M:%S")],
    "date": ["Today's date is " + datetime.datetime.now().strftime("%Y-%m-%d")]
}

def chatbot_response(user_input):
    """Return chatbot response based on user input."""
    user_input = user_input.lower().strip()

    if user_input in responses:
        return random.choice(responses[user_input])
    
    if "hello" in user_input or "hi" in user_input:
        return random.choice(responses["hello"])
    elif "how are you" in user_input:
        return random.choice(responses["how are you"])
    elif "thank" in user_input:
        return random.choice(responses["thanks"])
    elif "time" in user_input:
        return responses["time"][0]
    elif "date" in user_input:
        return responses["date"][0]
    elif "bye" in user_input:
        return random.choice(responses["bye"])
    
    return "Sorry, I didn't understand that. Can you rephrase?"

def start_chatbot():
    print("🤖 Chatbot is online! (Type 'bye' to exit)\n")
    
    while True:
        user_input = input("You: ")
        
        if "bye" in user_input.lower():
            print("Bot:", chatbot_response(user_input))
            break
        
        reply = chatbot_response(user_input)
        print("Bot:", reply)

if __name__ == "__main__":
    start_chatbot()
