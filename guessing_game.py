import random 

def play_guessing_game():
    """
    A simple number guessing game.
    Player has 5 attempts to guess a random number between 1 and 50.
    """
    print("🎯 WELCOME TO THE NUMBER GUESSING GAME! 🎯\n")
    print("I am thinking of a number between 1 and 50.")
    print("You have exactly 5 attempts to guess it right.\n")
    
    secret_number = random.randint(1, 50)
    attempts_left = 5
    
    while attempts_left > 0:
        print(f"❤️  Attempts left: {attempts_left}")
        
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.\n")
            continue
        
        if guess == secret_number:
            print(f"🎊 Congratulations! You guessed the number {secret_number} correctly.")
            return
        elif guess > secret_number:
            print("🔼 Your guessed number is too high. Try a lower number.\n")
        else:
            print("🔽 Your guessed number is too low. Try a higher number.\n")
        
        attempts_left -= 1
    
    print("💀 GAME OVER 💀, you ran out of attempts.")
    print(f"The correct number was {secret_number}.")

if __name__ == "__main__":
    play_guessing_game()