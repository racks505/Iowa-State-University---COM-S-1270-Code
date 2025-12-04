import random

player_wins = 0
comp_wins = 0

def generateComputerMove():
    options = ["rock", "paper", "scissors"]
    return random.choice(options)

def determineWinner(user_input, computer_move):
    if user_input == computer_move:
        return "draw"
    elif (user_input == "rock" and computer_move == "scissors") or \
         (user_input == "paper" and computer_move == "rock") or \
         (user_input == "scissors" and computer_move == "paper"):
        return "user"
    else:
        return "computer"

def playRound(user_input, computer_move):
    print(f"Computer chose: {computer_move}")
    winner = determineWinner(user_input, computer_move)
    if winner == "user":
        print("You win this round!")
        return(1)
    elif winner == "computer":
        print("Computer wins this round!")
        return(2)
    else:
        print("It's a draw!")

def main():
    comp_wins = 0
    player_wins = 0
    rounds = int(input("Please input an odd number of rounds: "))
    for i in range(rounds):
        user_input = input("Input rock, paper, or scissors: ").lower()
        computer_move = generateComputerMove()
        who_won = playRound(user_input, computer_move)
        if who_won == 1:
            player_wins += 1
        elif who_won == 2:
            comp_wins += 1
        if player_wins >= ((rounds // 2) + 1) or comp_wins >= ((rounds // 2) + 1):
            break
    if player_wins > comp_wins:
        print("Player wins the game!")
    elif comp_wins > player_wins:
        print("Computer wins the game!")
    else:
        print("The game is a draw!")

if __name__ == "__main__":
    main()
