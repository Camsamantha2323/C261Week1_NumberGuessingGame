# Samantha Cameron
# C261 
# Lab: Number Guessing Game

import random

def play_game():
    upper_limit = int(input("Enter the upper limit for the guessing range: "))
    answer = random.randint(1, upper_limit)
    print(f"I'm thinking of a number between 1 and {upper_limit}. Can you guess it?")
    
    while True:
        try:
            guess = int(input("Enter your guess: "))
            if guess < answer:
                print("Too low. Try again.")
            elif guess > answer:
                print("Too high. Try again.")
            else:
                print("You guessed it! Way to go!")
                break
        except ValueError:
            print("Please enter a valid integer.")

def main():
    print("Welcome to the Number Guessing Game!")
    while True:
        play_game()
        play_again = input("Would you like to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("Thank you for playing. Have a nice day!")
            break  # <-- This was missing

if __name__ == "__main__":
    main()