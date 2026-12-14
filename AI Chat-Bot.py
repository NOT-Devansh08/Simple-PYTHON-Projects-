import random
from datetime import datetime

print("=========================================")
print("          Welcome to PyBot!              ")
print("=========================================")

name = input("PyBot: What is your name? ").strip() or "Friend"
print(f"PyBot: Hello {name}! Type 'help' to see everything I can do, or 'quit' to exit.")

# Simple dictionary of keywords and lists of replies
replies = {
    "hi": [
        f"Hi {name}!",
        "Hello there!",
        f"Hey {name}, good to see you!"
    ],
    "hello": [
        f"Hello {name}!",
        "Hi! How can I help you today?",
        "Greetings!"
    ],
    "how are you": [
        "I am doing great, thanks for asking!",
        "All systems running smoothly!",
        "Feeling awesome today!"
    ],
    "your name": [
        "I am PyBot, your Python chat assistant.",
        "My name is PyBot!"
    ],
    "who made you": [
        "I was created using Python!",
        "A Python programmer built me."
    ],
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "What do you call a fake noodle? An impasta!",
        "Why did the computer get cold? Because it forgot to close Windows!",
        "What do you call a bear with no teeth? A gummy bear!"
    ],
    "fact": [
        "Python was named after the comedy group Monty Python, not the snake.",
        "Honey never spoils. 3,000-year-old honey is still safe to eat!",
        "Octopuses have three hearts.",
        "A day on Venus is longer than a year on Venus."
    ],
    "motivate": [
        "Every expert was once a beginner. Keep going!",
        "Small steps every day add up to big results.",
        "Mistakes are proof that you are trying!"
    ],
    "thank": [
        "You are very welcome!",
        f"Anytime, {name}!",
        "Happy to help!"
    ]
}

fallbacks = [
    "That is interesting! Tell me more.",
    f"I am not sure how to answer that yet, {name}. Type 'teach' to train me!",
    "Hmm, I haven't learned about that yet.",
    "Cool! What else would you like to talk about?"
]

# Main chat loop
while True:
    user = input(f"\n{name}: ").lower().strip()

    if not user:
        continue

    # 1. Exit the program
    if user in ["quit", "exit", "bye"]:
        print(f"PyBot: Goodbye {name}! Have a great day!")
        break

    # 2. Show all available commands
    elif user == "help":
        print("PyBot: Here is what you can try:")
        print("  - Chat: 'hi', 'how are you', 'your name', 'thank you'")
        print("  - Fun: 'joke', 'fact', 'motivate', 'coin', 'dice'")
        print("  - Tools: 'time', 'date', 'calc 10 + 5'")
        print("  - Train: 'teach' (add your own replies) or 'list' (see what I know)")

    # 3. Check current time and date
    elif "time" in user:
        now = datetime.now().strftime("%I:%M %p")
        print(f"PyBot: The current time is {now}.")

    elif "date" in user:
        today = datetime.now().strftime("%B %d, %Y")
        print(f"PyBot: Today's date is {today}.")

    # 4. Mini-games: Coin flip & Dice roll
    elif "coin" in user or "flip" in user:
        side = random.choice(["Heads", "Tails"])
        print(f"PyBot: I flipped a coin and got... {side}!")

    elif "dice" in user or "roll" in user:
        number = random.randint(1, 6)
        print(f"PyBot: I rolled a 6-sided die and got... {number}!")

    # 5. Simple calculator
    elif user.startswith("calc "):
        math_text = user[5:]
        try:
            answer = eval(math_text)
            print(f"PyBot: The answer is {answer}")
        except Exception:
            print("PyBot: Sorry, I could not solve that. Try something like 'calc 12 * 4'.")

    # 6. Teach PyBot new responses
    elif user == "teach":
        new_word = input("PyBot: What word should I listen for? ").lower().strip()
        new_reply = input(f"PyBot: What should I reply when you say '{new_word}'? ").strip()
        if new_word and new_reply:
            if new_word in replies:
                replies[new_word].append(new_reply)
            else:
                replies[new_word] = [new_reply]
            print("PyBot: Got it! I learned a new reply.")
        else:
            print("PyBot: Nothing was saved.")

    # 7. View all learned trigger words
    elif user == "list":
        keywords = ", ".join(replies.keys())
        print(f"PyBot: I know replies for: {keywords}")

    # 8. Match keywords from the dictionary
    else:
        for word in replies:
            if word in user:
                print("PyBot:", random.choice(replies[word]))
                break
        else:
            print("PyBot:", random.choice(fallbacks))
#quest 6 complete
