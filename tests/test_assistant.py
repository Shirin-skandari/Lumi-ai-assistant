from lumi.assistant import LumiAssistant
    
def test_default_name():
    assistant = LumiAssistant()
    
    assert assistant.name == "Lumi"
    
def test_greeting():
    assistant = LumiAssistant()
    
    assert assistant.greet() == (
        "Hi! I'm Lumi. How can I help you?"
    )
    
def test_custom_name():
    assistant = LumiAssistant("Nova")
    
    assert assistant.greet() == (
        "Hi! I'm Nova. How can I help you?"
    )
def test_chat_hello():
    assistant = LumiAssistant()
        
    assert assistant.chat("hello") == (
        "Lumi: Hi! How can I help you?"
    )
        
def test_chat_case_insensitive():
    assistant = LumiAssistant()
        
    assert assistant.chat("HELLO") == (
        "Lumi: Hi! How can I help you?"
    )
    
def test_chat_how_are_you():
    assistant = LumiAssistant()
    
    assert assistant.chat("How are you?") == (
        "Lumi: I'm doing great! Thanks for asking."
    )    
        
def test_chat_name():
    assistant = LumiAssistant()
    
    assert assistant.chat("What is your name?") == (
        "Lumi: I'm Lumi!"
    )
    
def test_chat_unknown_message():
    assistant = LumiAssistant()
    
    assert assistant.chat("Good Morning") == (
        "Lumi: I'm not sure how to respond to that yet."
    )
    
def test_chat_empty_message():
    assistant = LumiAssistant()
    
    assert assistant.chat("") == "Please type a message."
    
def test_chat_whitespace_message():
    assistant = LumiAssistant()
    
    assert assistant.chat("     ") == "Please type a message."
    
def test_chat_greeting_in_longer_message():
    assistant = LumiAssistant()
    
    assert assistant.chat("hello lumi") == (
        "Lumi: Hi! How can I help you?"
    )
    

def test_chat_hey_there():
    assistant = LumiAssistant()
    
    assert assistant.chat("hey there") == (
        "Lumi: Hi! How can I help you?"    
    )
    

    