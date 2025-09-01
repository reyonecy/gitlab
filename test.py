# demo.py
# A simple Python program for Git lab demo

import random
import datetime

def greet_user():
    greetings = ["Hello", "Hi", "Hey", "Welcome", "Greetings"]
    return random.choice(greetings)

def main():
    user = input("Enter your name: ")
    print(f"{greet_user()}, {user}!")
    print(f"Today's date and time is: {datetime.datetime.now()}")

if __name__ == "__main__":
    main()
