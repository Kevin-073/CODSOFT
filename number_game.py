import random

def play_game():
    score = 0
    play_again = True

    print("=== Welcome to Number Guessing Game ===")

    while play_again:
        number = random.randint(1, 100)
        attempts = 5
        guessed = False

        print("\nGuess a number between 1 and 100")
        print("You have 5 attempts.")

        while attempts > 0:
            try:
                guess = int(input("Enter your guess: "))
            except ValueError:
                print("Please enter a valid number!")
                continue

            if guess == number:
                print("🎉 Correct! You guessed the number.")
                score += 1
                guessed = True
                break
            elif guess > number:
                print("Too high!")
            else:
                print("Too low!")

            attempts -= 1
            print("Remaining attempts:", attempts)

        if not guessed:
            print("❌ You lost! The number was:", number)

        print("Your current score:", score)

        choice = input("Do you want to play again? (yes/no): ").lower()
        if choice != "yes":
            play_again = False

    print("Thanks for playing!")

if __name__ == "__main__":
    play_game()