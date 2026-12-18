from lumi.assistant import LumiAssistant

def main() -> None:
    assistant = LumiAssistant()
    print(assistant.greet())
    while True:
        message = input("You: ")
        if message.lower() == "quit":
            print("Goodbye!")
            break
        
        response = assistant.chat(message)    
        print(response)
if __name__ == "__main__":
    main()