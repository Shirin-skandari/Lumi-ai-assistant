def get_responses(name: str) -> dict:
    return {
        "hello": f"{name}: Hi! How can I help you?",
        "hi": f"{name}: Hi! How can I help you?",
        "hey": f"{name}: Hi! How can I help you?",
        "how are you?": f"{name}: I'm doing great! Thanks for asking.",
        "what is your name?": f"{name}: I'm {name}!"
    }