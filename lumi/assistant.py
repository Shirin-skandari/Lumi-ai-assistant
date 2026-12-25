from lumi.responses import get_responses

class LumiAssistant:
    def __init__(self, name: str = "Lumi"):
        self.name = name

    def greet(self) -> str:
        return f"Hi! I'm {self.name}. How can I help you?"

    def chat(self, message: str) -> str:
        if not message.strip():
            return "Please type a message."

        message = message.strip().lower()
        
        responses = get_responses(self.name)
        
        for keyword, response in responses.items():
            if " " in keyword:
                if keyword in message:
                    return response
            elif keyword in message.split():
                return response
        
        return f"{self.name}: I'm not sure how to respond to that yet."
        