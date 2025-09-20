#!/usr/bin/env python3
""" 
password_generator.py
A simple command-line password generator for beginners.

Features:
- User chooses password length
- Includes uppercase, lowercase, numbers, and symbols
- Option to generate multiple passwords
- Input validation
"""

import random
import string

def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length should be at least 4.")
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Enter password length (default 12): ") or 12)
        count = int(input("How many passwords to generate? (default 1): ") or 1)
        print("\nGenerated Password(s):")
        for i in range(count):
            print(f"{i+1}. {generate_password(length)}")
    except ValueError as e:
        print("Invalid input:", e)

if __name__ == "__main__":
    main()
