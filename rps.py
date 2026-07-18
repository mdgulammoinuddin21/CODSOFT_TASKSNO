import random


def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "Tie"

    if (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        return "User"

    return "Computer"


def play_game():
    choices = ["rock", "paper", "scissors"]

    user_score = 0
    computer_score = 0
    round_number = 1

    print("=" * 50)
    print("        ROCK PAPER SCISSORS GAME")
    print("=" * 50)
    print("Instructions:")
    print("1. Enter Rock, Paper, or Scissors.")
    print("2. Type 'exit' anytime to quit.\n")

    while True:
        print(f"\n--------- Round {round_number} ---------")

        user_choice = input("Your Choice: ").lower()

        if user_choice == "exit":
            break

        if user_choice not in choices:
            print("Invalid choice! Please enter Rock, Paper, or Scissors.")
            continue

        computer_choice = random.choice(choices)

        print(f"\nYou chose      : {user_choice.capitalize()}")
        print(f"Computer chose : {computer_choice.capitalize()}")

        result = determine_winner(user_choice, computer_choice)

        if result == "Tie":
            print("\nResult : It's a Tie!")
        elif result == "User":
            print("\nResult : You Win!")
            user_score += 1
        else:
            print("\nResult : Computer Wins!")
            computer_score += 1

        print("\nCurrent Score")
        print(f"You      : {user_score}")
        print(f"Computer : {computer_score}")

        play_again = input("\nPlay another round? (y/n): ").lower()

        if play_again != "y":
            break

        round_number += 1

    print("\n" + "=" * 50)
    print("               GAME OVER")
    print("=" * 50)
    print(f"Final Score")
    print(f"You      : {user_score}")
    print(f"Computer : {computer_score}")

    if user_score > computer_score:
        print("\n🏆 Congratulations! You won the game.")
    elif computer_score > user_score:
        print("\n🤖 Computer won the game.")
    else:
        print("\n🤝 The game ended in a tie.")

    print("\nThank you for playing!")


if __name__ == "__main__":
    play_game()