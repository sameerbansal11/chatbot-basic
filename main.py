#!/usr/bin/env python3
"""
chatbot-basic
A rule-based chatbot with pattern matching, context awareness,
and multiple conversation topics.

Author: Sameer Bansal
Reg No: RA2311032010061
College: SRM Institute of Science and Technology
Branch: B.Tech CSE (IoT) | Batch: 2023-2027
"""

import re
import random
import datetime
import os

# ── Knowledge Base ────────────────────────────────────────
PATTERNS = [
    # Greetings
    (
        r"\b(hi|hello|hey|howdy|hiya|sup|what\'s up)\b",
        [
            "Hey there! 👋 I'm SRM-Bot. How can I help you?",
            "Hello! Great to see you! What's on your mind?",
            "Hi! I'm here and ready to chat! 😊",
        ],
    ),
    # How are you
    (
        r"\b(how are you|how r u|how are u|you doing|you good)\b",
        [
            "I'm doing great, thanks for asking! 😄 How about you?",
            "Always running at 100%! What can I do for you?",
            "Fantastic! Ready to help you with anything. 🚀",
        ],
    ),
    # Name
    (
        r"\b(what is your name|who are you|your name|tell me about yourself)\b",
        [
            "I'm SRM-Bot 🤖 — a rule-based chatbot built by Sameer Bansal at SRMIST!",
            "My name is SRM-Bot! Created by Sameer Bansal, CSE IoT, SRMIST 2023-2027.",
            "I'm SRM-Bot, your friendly AI assistant made with Python!",
        ],
    ),
    # Creator
    (
        r"\b(who made you|who created you|who built you|your creator|your developer)\b",
        [
            "I was built by Sameer Bansal 👨‍💻 — B.Tech CSE IoT student at SRMIST, Kattankulathur!",
            "Sameer Bansal created me as part of his placement portfolio at SRM IST!",
            "My creator is Sameer Bansal, Reg No: RA2311032010061, SRMIST 2023-2027.",
        ],
    ),
    # College
    (
        r"\b(srm|srmist|your college|college|university)\b",
        [
            "SRM Institute of Science and Technology is one of India's top private universities! 🎓",
            "SRMIST Kattankulathur — Ranked among top engineering colleges in India!",
            "SRM IST offers amazing placements and has tie-ups with top companies like Amazon, Google, and Microsoft!",
        ],
    ),
    # Time
    (
        r"\b(what time|current time|time now|what\'s the time)\b",
        [f"The current time is {datetime.datetime.now().strftime('%I:%M %p')} ⏰"],
    ),
    # Date
    (
        r"\b(what date|today\'s date|current date|what day)\b",
        [f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')} 📅"],
    ),
    # Weather (simulated)
    (
        r"\b(weather|temperature outside|how hot|how cold)\b",
        [
            "I can't check live weather, but you can visit weather.com! 🌤️",
            "Try asking Google — 'weather in Kattankulathur'! 🌦️",
            "Chennai weather is usually hot and humid! 🌞 Stay hydrated, Sameer!",
        ],
    ),
    # Python
    (
        r"\b(python|programming|coding|code)\b",
        [
            "Python is awesome! 🐍 It's great for AI, Data Science, IoT, and Web Dev!",
            "I love Python! It's the language I'm built with 😄",
            "Python tip: Use list comprehensions for cleaner code! `[x**2 for x in range(10)]`",
        ],
    ),
    # IoT
    (
        r"\b(iot|internet of things|sensor|raspberry pi|arduino)\b",
        [
            "IoT is the future! 🌐 Connecting physical devices to the internet is amazing!",
            "Raspberry Pi and Arduino are great IoT platforms to get started with!",
            "IoT use cases: Smart homes, smart parking, health monitoring, agriculture! 🌱",
        ],
    ),
    # AI / Machine Learning
    (
        r"\b(ai|artificial intelligence|machine learning|deep learning|ml)\b",
        [
            "AI is transforming every industry! 🤖 From healthcare to finance!",
            "Machine Learning tip: Always clean your data before training models!",
            "Deep Learning uses neural networks inspired by the human brain! 🧠",
        ],
    ),
    # Jokes
    (
        r"\b(joke|funny|make me laugh|tell me a joke)\b",
        [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
            "Why did the Python developer wear glasses? Because he couldn't C! 👓😂",
            "How many programmers does it take to change a light bulb? None — that's a hardware problem! 💡😂",
            "A SQL query walks into a bar, walks up to two tables and asks... 'Can I JOIN you?' 😂",
        ],
    ),
    # Help
    (
        r"\b(help|what can you do|commands|options)\b",
        [
            "I can chat about: Python, IoT, AI, SRM, jokes, time, date, and more! Just ask! 💬",
            "Try asking me: 'tell me a joke', 'what is IoT', 'what time is it', or just say hello!",
            "I understand natural conversation! Just type anything and I'll respond! 😊",
        ],
    ),
    # Thanks
    (
        r"\b(thanks|thank you|thankyou|ty|thx|appreciate)\b",
        [
            "You're welcome! 😊 Happy to help!",
            "Anytime! That's what I'm here for! 🙌",
            "My pleasure! Is there anything else you'd like to know? 😄",
        ],
    ),
    # Goodbye
    (
        r"\b(bye|goodbye|exit|quit|see you|later|cya)\b",
        [
            "Goodbye! 👋 Have a great day!",
            "See you later! Keep coding! 💻",
            "Bye! Come back anytime! 😊",
        ],
    ),
    # Insults / Negative
    (
        r"\b(stupid|dumb|idiot|useless|bad bot|hate you)\b",
        [
            "I'm sorry to hear that 😕 I'm still learning! Please be kind.",
            "I'm doing my best! Let me know how I can improve 🙏",
            "That's okay! I'll try to do better. What can I help you with? 😊",
        ],
    ),
    # Compliments
    (
        r"\b(good bot|nice|awesome|great|amazing|love you|you\'re good)\b",
        [
            "Thank you so much! 😄 You made my day!",
            "That's very kind of you! 🌟",
            "Aww thank you! You're awesome too! 🚀",
        ],
    ),
    # Placement / Jobs
    (
        r"\b(placement|job|internship|career|salary|package)\b",
        [
            "SRMIST has great placements! Companies like Amazon, Microsoft, and Google visit campus! 💼",
            "Pro tip: Build projects on GitHub, get internships, and crack DSA for placements! 🎯",
            "Average package at SRMIST CSE is around 7-8 LPA with highest going up to 60 LPA! 🤑",
        ],
    ),
    # Math questions
    (r"(\d+)\s*\+\s*(\d+)", ["MATH"]),
    (r"(\d+)\s*\-\s*(\d+)", ["MATH"]),
    (r"(\d+)\s*\*\s*(\d+)", ["MATH"]),
    (r"(\d+)\s*/\s*(\d+)", ["MATH"]),
]

FALLBACK_RESPONSES = [
    "Hmm, I'm not sure about that 🤔 Can you rephrase?",
    "Interesting! Tell me more? I'm still learning 😊",
    "I don't have an answer for that yet, but I'm improving! 🚀",
    "That's beyond my knowledge for now! Try asking about Python, IoT, or SRM 😄",
    "Could you ask that differently? I want to help! 💬",
]


# ── Math Evaluator ────────────────────────────────────────
def evaluate_math(user_input):
    """Safely evaluate basic math expressions"""
    try:
        expression = re.sub(r"[^0-9+\-*/().\s]", "", user_input)
        if expression.strip():
            result = eval(expression)
            return f"🧮 {expression.strip()} = {result}"
    except Exception:
        pass
    return None


# ── Pattern Matcher ───────────────────────────────────────
def get_response(user_input):
    user_input_lower = user_input.lower().strip()

    # Check for math first
    if re.search(r"\d+\s*[\+\-\*/]\s*\d+", user_input_lower):
        math_result = evaluate_math(user_input_lower)
        if math_result:
            return math_result

    # Match against patterns
    for pattern, responses in PATTERNS:
        if re.search(pattern, user_input_lower):
            if responses == ["MATH"]:
                continue
            return random.choice(responses)

    # Fallback
    return random.choice(FALLBACK_RESPONSES)


# ── Chat History ──────────────────────────────────────────
chat_history = []


def save_history():
    """Save chat history to a text file"""
    filename = f"chat_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("SRM-Bot Chat History\n")
        f.write(f"Date: {datetime.datetime.now().strftime('%A, %B %d, %Y %I:%M %p')}\n")
        f.write("=" * 50 + "\n\n")
        for role, message in chat_history:
            f.write(f"{role}: {message}\n")
    print(f"\n💾 Chat saved to: {filename}")


# ── Main Chat Loop ────────────────────────────────────────
def main():
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 50)
    print("       🤖 SRM-BOT — RULE BASED CHATBOT")
    print("     Author : Sameer Bansal | RA2311032010061")
    print("     College: SRMIST Kattankulathur")
    print("=" * 50)
    print("\nHello! I'm SRM-Bot 👋 Type 'help' for options.")
    print("Type 'save' to save chat | 'quit' to exit\n")
    print("-" * 50)

    while True:
        try:
            user_input = input("\n  You: ").strip()

            if not user_input:
                print("  🤖 Bot: Please type something! 😊")
                continue

            if user_input.lower() in ["quit", "exit", "q"]:
                print("\n  🤖 Bot: Goodbye! Keep coding! 💻👋")
                save_choice = input("\n  Save chat history? (y/n): ").strip().lower()
                if save_choice == "y":
                    save_history()
                break

            if user_input.lower() == "save":
                save_history()
                continue

            if user_input.lower() == "history":
                print("\n  📜 CHAT HISTORY:")
                print("  " + "-" * 40)
                if not chat_history:
                    print("  No messages yet.")
                for role, msg in chat_history[-10:]:
                    print(f"  {role}: {msg}")
                print("  " + "-" * 40)
                continue

            # Get and display response
            response = get_response(user_input)
            print(f"\n  🤖 Bot: {response}")

            # Store in history
            chat_history.append(("You", user_input))
            chat_history.append(("Bot", response))

        except KeyboardInterrupt:
            print("\n\n  🤖 Bot: Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
