# version 3.0
import random

score = 0

while True:

    print("\n===== NUMBER GUESSING GAME =====")
    print("1. Easy (1-20)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    choice = input("Select difficulty: ")

    if choice == "1":
        maximum = 20
        attempts = 7

    elif choice == "2":
        maximum = 50
        attempts = 5

    elif choice == "3":
        maximum = 100
        attempts = 3

    else:
        print("Invalid choice!")
        continue

    number = random.randint(1, maximum)

    while attempts > 0:

        guess = int(input("Enter your guess: "))

        if guess == number:
            print("Congratulations! You won!")
            score += attempts * 10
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

    print("Your total score:", score)

    again = input("Play Again? (yes/no): ").lower()

    if again != "yes":
        print("Thanks for playing!")
        break