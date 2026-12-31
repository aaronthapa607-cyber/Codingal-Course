print("=== Welcome to the Number Guessing Challenge! === ")
print("You will be given 5 attempts to guess a number between 1 and 50 inclusive.")

secret_number = 31
lives = 5

while lives > 0:
    print("\nLives remaining:", end = " ")
    for i in range(lives):
        print("♥", end = " ")
    print()

    challenge = int(input("Enter your guess: "))

    if challenge < 1 or challenge > 50:
        print("Invalid guess! Please enter a number between 1 and 50.")
        continue

    if challenge == secret_number:
        print("Congratulations! You guessed the secret number correctly! 🥳")
        break

    if challenge <= 5 or challenge >= 46:
        print("Hint system: Your guess is ice cold! 🧊")
    elif challenge <= 10 or challenge >= 42:
        print("Hint system: Your guess is cold! 🥶")
    elif challenge <= 25 or challenge >= 37:
        print("Hint system: Your guess is warm! 🌡")
    else:
        print("Hint system: Your guess is hot! 🔥 ")

    lives -= 1

if lives == 0:
    print(f"\nGame Over! You ran out of lives! The correct number was {secret_number}!")