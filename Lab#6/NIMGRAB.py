# noah sauer
# 10/10/2025
# coms1270 - assignment #3
# NIMGRAB Game

def intro():
    print("NIMGRAB")
    print()
    print("by Noah Sauer")
    print("COMS127")
    print()

def menu():
    menuinput = input("Enter your choice (1, 2, or 3): ")
    if menuinput == "1":
        print("Starting game...")
        return menuinput
    elif menuinput == "2":
        print("Instructions:")
        print("NIMGRAB is a game of strategy where two players take turns removing objects from piles.")
        print("On each turn, a player must remove at least one object, and may remove any number of objects provided they all come from the same pile.")
        print("The goal is to avoid being the player who removes the last object.")
        menuscreen()
        return menu()
    elif menuinput == "3":
        print("Quitting the game. Goodbye!")
        exit()
    else:
        print("Invalid choice. Please try again.")
        return menu()

def turn1d(player, pilecount):
    print(f"There are {pilecount} piles remaining.")
    move1 = move1d(player)
    if move1 >= 1 and move1 <= 3 and move1 <= pilecount:
        pilecount -= move1
        return pilecount
    else:
        print("Invalid move. Please try again.")
        return turn1d(player, pilecount)
    
def move1d(player):
    while True:
        move1 = input(f"{player}, how many piles do you want to remove? (1-3): ")
        if move1 in ["1", "2", "3"]:
            return int(move1)
        print("Invalid move. Please try again.")

def human():
    player1 = input("Enter name for Player 1: ")
    player2 = input("Enter name for Player 2: ")
    pilecount = 20
    while pilecount > 0:
        pilecount = turn1d(player1, pilecount)
        if pilecount <= 0:
            print(f"{player2} wins!")
            one1 = True
            while one1 == True:
                again = input("Do you want to play again? (y/n): ")
                if again == 'y':
                    menuscreen()
                    startgame()
                    return
                elif again == 'n':
                    return
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
        print(f"There are {pilecount} piles remaining.")
        print("|" * pilecount)
        pilecount = turn1d(player2, pilecount)
        print(f"There are {pilecount} piles remaining.")
        print("|" * pilecount)
        if pilecount <= 0:
            print(f"{player1} wins!")
            one1 = True
            while one1 == True:
                again = input("Do you want to play again? (y/n): ")
                if again == 'y':
                    menuscreen()
                    startgame()
                    return
                elif again == 'n':
                    return
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
    
def robot():
    player1 = input("Enter name for Player 1: ")
    player2 = "Robot"
    pilecount = 20
    while pilecount > 0:
        pilecount = turn1d(player1, pilecount)
        if pilecount <= 0:
            print(f"{player2} wins!")
            one1 = True
            while one1 == True:
                again = input("Do you want to play again? (y/n): ")
                if again == 'y':
                    menuscreen()
                    startgame()
                    return
                elif again == 'n':
                    return
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
        print(f"There are {pilecount} piles remaining.")
        print("|" * pilecount)
        if pilecount >= 15:
            move = 3
        elif pilecount % 4 == 0:
            move = 1
        elif pilecount % 4 == 3:
            move = 2
        elif pilecount % 4 == 2:
            move = 3
        elif pilecount % 4 == 1:
            move = 1
        elif pilecount == 1:
            move = 1
        elif pilecount == 2:
            move = 1
        elif pilecount == 3:
            move = 2
        elif pilecount == 4:
            move = 3
        elif pilecount == 5:
            move = 1
        else:
            move = pilecount % 4
        print(f"{player2} removes {move} piles.")
        pilecount -= move
        print(f"There are {pilecount} piles remaining.")
        print("|" * pilecount)
        if pilecount <= 0:
            print(f"{player1} wins!")
            one1 = True
            while one1 == True:
                again = input("Do you want to play again? (y/n): ")
                if again == 'y':
                    menuscreen()
                    startgame()
                    return
                elif again == 'n':
                    return
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")

def menuscreen():
    print("Menu")
    print("1. Start Game")
    print("2. Instructions")
    print("3. Quit")

def startgame():
    menuinput = menu()
    if menuinput == "1":
        runhumanrobot()

def runhumanrobot():
        secondesier = input("Would you like to play against a human or robot? (human/robot): ")
        if secondesier == "human":
            print("Starting game against human...")
            human()
        elif secondesier == "robot":
            print("Starting game against robot...")
            robot()
        else:
            print("Invalid choice. Please try again.")
            runhumanrobot()

def main():
    intro()
    menuscreen()
    startgame()



if __name__ == "__main__":
    main()