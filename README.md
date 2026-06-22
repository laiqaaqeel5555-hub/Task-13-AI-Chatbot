"""
run_chatbot.py — Interactive CLI runner for the AI Chatbot
Task 13: Context-Aware AI Chatbot using NLP

Run:
    python run_chatbot.py
"""

from model import train
from chatbot import chatbot
import os


def main():
    print("=" * 55)
    print("  🤖 AI Intern – Task 13")
    print("  Context-Aware AI Chatbot (NLP)")
    print("=" * 55)

    # Train if no saved model exists
    if not (os.path.exists("model.pkl") and os.path.exists("vectorizer.pkl")):
        print("\n🔧 Training model on intents …")
        train()

    print("\n💬 Chatbot is ready! Type 'exit' to quit.\n")

    # ── Example conversation ─────────────────────────────────────────────
    print("─── Example Conversation ───────────────────────────")
    demo = ["hi", "weather", "Karachi", "thanks", "bye"]
    for msg in demo:
        response = chatbot(msg, user_id="demo_user")
        print(f"  You: {msg}")
        print(f"  Bot: {response}\n")
    print("────────────────────────────────────────────────────\n")

    # ── Live interactive loop ─────────────────────────────────────────────
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            print("Bot: Goodbye! 👋")
            break
        response = chatbot(user_input, user_id="user1")
        print(f"Bot: {response}\n")


if __name__ == "__main__":
    main()
