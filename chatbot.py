# =========================
# UPRADED CHATBOT
# =========================

import datetime

class Chatbot:
    def __init__(self, name="PyBot"):
        self.name = name
        # Predefined keywords and responses
        self.responses = {
            "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
            "hi": ["Hello!", "Hi!", "Hey!"],
            "how are you": ["I am fine, thank you!", "Doing great! How about you?"],
            "your name": [f"I am {self.name}.", f"My name is {self.name}."],
            "bye": ["Goodbye! Have a nice day.", "See you later!"]
        }
        self.log_file = "conversation_log.txt"

    # Method to get response based on keywords
    def get_response(self, user_input):
        user_input = user_input.lower()
        for key in self.responses:
            if key in user_input:
                return self.responses[key][0]  # Return first response for simplicity
        return "Sorry, I don't understand."

    # Method to log conversation
    def log_conversation(self, user_input, bot_response):
        with open(self.log_file, "a") as file:
            time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{time} | You: {user_input} | {self.name}: {bot_response}\n")

    # Method to start chatbot
    def start_chat(self):
        print(f"Hi! I am {self.name}. Type 'quit' to exit.")
        while True:
            user_input = input("You: ")
            if user_input.lower() == "quit":
                print(f"{self.name}: Bye! Conversation saved in log.")
                break
            response = self.get_response(user_input)
            print(f"{self.name}: {response}")
            self.log_conversation(user_input, response)

# =========================
# RUN CHATBOT
# =========================
if __name__ == "__main__":
    bot = Chatbot()
    bot.start_chat()
