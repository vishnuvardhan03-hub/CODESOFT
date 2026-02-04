import random

def play_game():
    user_score = 0
    computer_score = 0
    choices = ["rock", "paper", "scissors"]

    print("--- Welcome to Rock-Paper-Scissors Game ---")
    print("Instructions: Type your choice. First to 3 wins the match")

    while True:
        # 1. User Input
        user_choice = input("\nEnter rock, paper, or scissors (or 'quit' to stop): ").lower()
        
        if user_choice == 'quit':
            break
        if user_choice not in choices:
            print("Invalid choice. Please try again.")
            continue

        # 2. Computer Selection
        computer_choice = random.choice(choices)

        # 3. Display Choices
        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        # 4. Game Logic
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "scissors" and computer_choice == "paper") or \
             (user_choice == "paper" and computer_choice == "rock"):
            print("You win this round")
            user_score += 1
        else:
            print("Computer wins this round")
            computer_score += 1

        # 5. Display Score
        print(f"Score -> You: {user_score} | Computer: {computer_score}")

        # Play Again / End Game logic
        if user_score == 3 or computer_score == 3:
            winner = "You" if user_score == 3 else "The Computer"
            print(f"\n*** {winner} won the match ***")
            
            play_again = input("Play another match? (yes/no): ").lower()
            if play_again != 'y':
                break
            else:
                user_score = 0
                computer_score = 0

    print("\nThanks for playing")

if __name__ == "__main__":
    play_game()