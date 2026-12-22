from art import logo
import random

def make_guess(num_attempts, actual_value):
    while num_attempts > 1:
        print(f"You have {num_attempts} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        num_attempts -= 1
        if guess == actual_value:
            print(f"Correct guess! The value is {guess}")
            return
        elif guess > actual_value:
            print(f"Too high. Guess again!")
        elif guess < actual_value:
            print(f"Too low. Guess again!")
        else:
            print(f"Guess again.")

    print(f"You have {num_attempts} attempt remaining to guess the number.")
    guess = int(input("Make a guess: "))
    if guess == actual_value:
        print(f"Correct guess! The value is {guess}")
        return
    else:
        print(f"Game over. The correct value is {actual_value}")

print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100")
value_to_guess = random.randint(1,100)
difficulty_level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

if difficulty_level == "easy":
    make_guess(10, value_to_guess)
else:
    make_guess(5, value_to_guess)

