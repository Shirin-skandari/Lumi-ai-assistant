def get_responses(name: str) -> dict:
    greeting = f"{name}: Hi! How can I help you?"
    return {
        "hello": greeting,
        "hi":greeting,
        "hey": greeting,
        "how are you?": f"{name}: I'm doing great! Thanks for asking.",
        "what is your name?": f"{name}: I'm {name}!"
    }