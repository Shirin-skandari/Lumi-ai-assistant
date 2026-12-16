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