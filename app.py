import random

def save_score(name, attempts_left, difficulty):
    with open("leaderboard.txt", "a") as file:
        file.write(f"{name} | {difficulty} | Score: {attempts_left}\n")


def show_leaderboard():
    print("\n--- LEADERBOARD ---")
    try:
        with open("leaderboard.txt", "r") as file:
            scores = file.read()
            print(scores if scores else "No scores yet.")
    except FileNotFoundError:
        print("No leaderboard yet. Be the first legend 😎")

# DIFFICULTY SELECTION

print("Welcome to the Number Guessing Game 🎮")
print("Choose difficulty:")
print("1. Easy (10 tries)")
print("2. Medium (7 tries)")
print("3. Hard (5 tries)")

choice = input("Enter choice (1/2/3): ")

if choice == "1":
    tries = 10
    difficulty = "Easy"
elif choice == "2":
    tries = 7
    difficulty = "Medium"
else:
    tries = 5
    difficulty = "Hard"

# GAME SETUP

secret_number = random.randint(1, 100)
wrong_guesses = 0

while tries > 0:
    guess = int(input("\nEnter your guess (1-100): "))

    if guess == secret_number:
        print("Correct! You win 🎉")

        name = input("Enter your name for leaderboard: ")
        save_score(name, tries, difficulty)

        break

    elif guess > secret_number:
        print("Too high!")
        tries -= 1
        wrong_guesses += 1

    else:
        print("Too low!")
        tries -= 1
        wrong_guesses += 1

    # HINT SYSTEM 
    if wrong_guesses == 3:
        if secret_number % 2 == 0:
            print("💡 Hint: The number is even.")
        else:
            print("💡 Hint: The number is odd.")

        if secret_number > 50:
            print("💡 Bonus hint: It's greater than 50.")
        else:
            print("💡 Bonus hint: It's 50 or less.")

    print(f"Remaining tries: {tries}")


if tries == 0:
    print(f"\nYou lost 💀 The number was {secret_number}")


show_leaderboard()