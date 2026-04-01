import random

def choose_difficulty():
    print("Choose difficulty level:")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Enter 1, 2, or 3: ")

        if choice == "1":
            return 10
        elif choice == "2":
            return 50
        elif choice == "3":
            return 100
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

def play_game():
    max_number = choose_difficulty()
    secret_number = random.randint(1, max_number)
    guesses = 0

    print(f"\nI have selected a number between 1 and {max_number}.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("Your guess: "))
            guesses += 1

            if guess < secret_number:
                print("Too low.")
            elif guess > secret_number:
                print("Too high.")
            else:
                print("\n Correct!")
                print(f"You guessed the number in {guesses} attempts.")
                break

        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    play_game()
