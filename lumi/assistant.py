class LumiAssistant:
    def __init__(self, name: str = "Lumi"):
        self.name = name
        
    def greet(self) -> str:
        return f"Hi! I'm {self.name}. How can I help you?"
    
    def chat(self, message: str) -> str:
        if not message.strip():
            return "Please type a  message."
        
        return f"{self.name}: I heard you say: {message}"