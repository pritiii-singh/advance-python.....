"""
Project 196: Rule-Based Conversational Chatbot
Concepts: pattern matching, intent routing, dictionary responses.
"""
import re

INTENTS = {
    r"\b(hello|hi|hey)\b": "Hello! How can I assist you with your Python code today?",
    r"\b(how are you)\b": "I'm running optimally and ready to help!",
    r"\b(what is your name)\b": "I am Antigravity Python Helper Bot.",
    r"\b(help|guide)\b": "You can ask me questions about programming, code, or general concepts.",
    r"\b(bye|exit|quit)\b": "Goodbye! Happy coding!"
}

def respond(message):
    for pattern, reply in INTENTS.items():
        if re.search(pattern, message, re.IGNORECASE):
            return reply
    return "That's interesting! Tell me more or ask a Python question."

def main():
    print("=== RULE-BASED PYTHON CHATBOT ===")
    print("Type 'exit' to quit chat.\n")
    while True:
        msg = input("You: ").strip()
        if not msg: continue
        reply = respond(msg)
        print(f"Bot: {reply}")
        if msg.lower() in ["bye", "exit", "quit"]:
            break

if __name__ == "__main__":
    main()
