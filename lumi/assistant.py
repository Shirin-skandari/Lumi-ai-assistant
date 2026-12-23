class LumiAssistant:
    def __init__(self, name: str = "Lumi"):
        self.name = name

    def greet(self) -> str:
        return f"Hi! I'm {self.name}. How can I help you?"

    def chat(self, message: str) -> str:
        if not message.strip():
            return "Please type a message."

        message = message.strip().lower()
        
        responses = {
            "hello": f"{self.name}: Hi! How can I help you?",
            "hi": f"{self.name}: Hi! How can I help you?",
            "hey": f"{self.name}: Hi! How can I help you?",
            "how are you?": f"{self.name}: I'm doing great! Thanks for asking.",
            "what is your name?": f"{self.name}: I'm {self.name}!"
        }
        
        for keyword, response in responses.items():
            if keyword in message:
                return response
        
        return f"{self.name}: I'm not sure how to respond to that yet."
        