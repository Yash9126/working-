# Number Guessing Game
import random

number = random.randint(1, 100)

attempts = 5

print("WELCOME TO NUMBER GUESSING GAME!")

while attempts > 0:

    guess = int(input("Guess a number (1-100): "))

    if guess == number:
        print("Congratulations! You won!")
        break

    elif guess > number:
        print("Too High!")

    else:
        print("Too Low!")

    attempts -= 1

    print("Attempts left:", attempts)

if attempts == 0:
    print("Game Over!")
    print("Correct number was:", number)