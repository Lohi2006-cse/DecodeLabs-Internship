import datetime
import random

print("=" * 60)
print("      🤖 SMART STUDENT ASSISTANT 🤖")
print("=" * 60)

name = input("Enter your name: ")

print(f"\nHello {name}! I am your Smart Student Assistant.")
print("Welcome! Type 'help' to see all available commands.")
print("-" * 60)

while True:

    user = input("\nYou: ").lower()

    # Greetings
    if user in ["hi", "hello", "hey"]:
        print(f"Bot: Hello {name}! Nice to meet you.")

    # Who are you
    elif "who are you" in user:
        print("Bot: I am Smart Student Assistant, a Rule-Based AI Chatbot.")

    # What can you do
    elif "what can you do" in user:
        print("Bot: I can tell the date, time, day, jokes, study tips, motivate you, play games, and perform calculations.")

    # Current Time
    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current Time =", current_time)

    # Current Date
    elif "date" in user:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date =", current_date)

    # Current Day
    elif "day" in user:
        today = datetime.datetime.now().strftime("%A")
        print("Bot: Today is", today)

    # Study Tips
    elif "study tip" in user:
        tips = [
            "Study for 50 minutes and take a 10-minute break.",
            "Practice previous year questions.",
            "Revise important formulas daily.",
            "Make short notes for quick revision."
        ]
        print("Bot:", random.choice(tips))

    # Motivation
    elif "motivate me" in user:
        quotes = [
            "Success is the sum of small efforts repeated daily.",
            "Believe in yourself.",
            "Dream big and dare to fail.",
            "Every expert was once a beginner.",
            "Your future is created by what you do today."
        ]
        print("Bot:", random.choice(quotes))

    # Jokes
    elif "joke" in user:
        jokes = [
            "Why was the computer cold? It left its Windows open.",
            "Why did the computer visit the doctor? It had a virus."
        ]
        print("Bot:", random.choice(jokes))

    # Mood Detection
    elif "sad" in user:
        print("Bot: Don't worry. Every challenge is temporary. Keep going!")

    elif "happy" in user:
        print("Bot: That's wonderful! Keep smiling and stay positive.")

    # Subject Suggestions
    elif "subject" in user:
        print("Bot: Try learning Python, AI, Machine Learning, DBMS, Flutter, and Cyber Security.")

    # Exam Tips
    elif "exam tip" in user:
        print("Bot: Focus on important modules and previous-year questions first.")

    # Guess Number Game
    elif "play game" in user:

        number = random.randint(1, 5)

        try:
            guess = int(input("Guess a number between 1 and 5: "))

            if guess == number:
                print("Bot: 🎉 Congratulations! You guessed correctly.")
            else:
                print(f"Bot: ❌ Wrong! The correct number was {number}")

        except:
            print("Bot: Please enter a valid number.")

    # Calculator Mode
    elif "calculator" in user:

        print("\n===== CALCULATOR MODE =====")
        print("Operations: +  -  *  /")
        print("Type 'back' to return to chatbot")

        while True:

            calc_input = input("Calculator: ")

            if calc_input.lower() == "back":
                print("Returning to chatbot...")
                break

            try:
                result = eval(calc_input)
                print("Result =", result)

            except:
                print("Invalid expression!")

    
    # Password Strength Checker
    elif "password check" in user:

        password = input("Enter password: ")

        if len(password) >= 8:
            print("Bot: Strong Password ✅")
        else:
            print("Bot: Weak Password ❌")
            print("Bot: Try using at least 8 characters.")

    # Attendance Calculator
    elif "attendance" in user:

        try:
            attended = int(input("Classes attended: "))
            total = int(input("Total classes: "))

            percentage = (attended / total) * 100

            print("Bot: Attendance Percentage =", round(percentage, 2), "%")

            if percentage >= 75:
                print("Bot: Great! You satisfy the attendance requirement. ✅")
            else:
                print("Bot: Warning! Attendance is below 75%. ⚠️")

        except:
            print("Bot: Invalid input.")

    # Help Menu
    elif user == "help":
        print("""
================ COMMAND LIST ================

hi
hello
hey

who are you

what can you do

time

date

day

study tip

motivate me

joke

sad

happy

subject

exam tip

play game

calculator


password check

attendance

help

bye
exit
quit

==============================================
        """)

    # Exit
    elif user in ["bye", "exit", "quit"]:
        print(f"Bot: Goodbye {name}! Have a great day.")
        break

    # Unknown Command
    else:
        print("Bot: Sorry, I don't understand that command.")
        print("Bot: Type 'help' to see available commands.")