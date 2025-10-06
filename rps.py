import random

def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def get_winner(player, computer): 
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "You win! "
    else:
        return "Computer wins! "


def play_game():
    print("=== Rock, Paper, Scissors Game ===")
    player = input("Choose rock, paper, or scissors: ").lower()
    
    if player not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please try again.")
        return
    
    if player == 'quit':
        print("Thanks for playing!")
        exit()
    
    computer = get_computer_choice()
    print(f"Computer chose: {computer}")
    
    result = get_winner(player, computer)
    print(result)


while True:
    play_game()
    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break
