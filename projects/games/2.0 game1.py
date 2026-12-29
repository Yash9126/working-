# version 2.0
import random

print("🎮 NUMBER GUESSING GAME")

print("1. Easy (1-20)")
print("2. Medium (1-50)")
print("3. Hard (1-100)")

choice = int(input("Select difficulty: "))

if choice == 1:
    maximum = 20
    attempts = 7

elif choice == 2:
    maximum = 50
    attempts = 5

else:
    maximum = 100
    attempts = 3

number = random.randint(1, maximum)

while attempts > 0:

    guess = int(input("Enter your guess: "))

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
    print("Correct number:", number)