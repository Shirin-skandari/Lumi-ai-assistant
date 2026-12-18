class LumiAssistant:
    def __init__(self, name: str = "Lumi"):
        self.name = name

    def greet(self) -> str:
        return f"Hi! I'm {self.name}. How can I help you?"

    def chat(self, message: str) -> str:
        if not message.strip():
            return "Please type a message."

        message = message.strip().lower()

        if message == "hello":
            return f"{self.name}: Hi! How can I help you?"

        elif message == "how are you?":
            return f"{self.name}: I'm doing great! Thanks for asking."

        elif message == "what is your name?":
            return f"{self.name}: I'm {self.name}!"

        else:
            return f"{self.name}: I'm not sure how to respond to that yet."