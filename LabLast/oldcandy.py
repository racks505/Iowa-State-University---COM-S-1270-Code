import random

deadspace = "        "

def generate_board():
    board = ["R ", "G ", "B ", "O ", "P "] * 3
    random.shuffle(board)
    return board

def generate_deck(decks):
    deck = ["R ", "G ", "B ", "O ", "P "] * decks
    random.shuffle(deck)
    return deck

def draw_board(board, deck, defult_row1, defult_row2, defult_row3, defult_row4):
    print(deadspace + defult_row1)
    print(deadspace + defult_row2)
    print(deadspace + defult_row3)
    print(deadspace + defult_row4)
    print(" start  " + "".join(board))
    print(" cards  " + "".join(deck))
    print("-" * 50)

def turngo(players, deck, current_player):
    drawn_card = None
    print(f"Player {current_player}'s turn")
    if players[current_player] == "H":
        action = input("Do you want to draw or shuffle the deck? (d/s) ").lower()
        if action == "d":
            deck.append(deck[0])
            drawn_card = deck.pop(0)
            print(f"You drew {drawn_card}")
        elif action == "s":
            random.shuffle(deck)
            print("Deck shuffled")
    else:
        if random.random() < 0.3:
            random.shuffle(deck)
            print("AI shuffled the deck")
        else:
            deck.append(deck[0])
            drawn_card = deck.pop(0)
            print(f"AI drew {drawn_card}")
    return drawn_card

def get_background_information():
    while True:
        decks = input("Enter the amount of decks (1-5): ")
        if decks.isdigit() and 1 <= int(decks) <= 5:
            decks = int(decks)
            break
    while True:
        humans_in = input("Enter the amount of humans playing(1-4): ")
        if humans_in.isdigit() and 1 <= int(humans_in) <= 4:
            humans_in = int(humans_in)
            break
    return decks, humans_in

def desiding_players(human_in):
    players = {1: "H", 2: "R", 3: "R", 4: "R"}
    for i in range(2, human_in + 1):
        players[i] = "H"
    return players

def update_board(board, drawn_card, current_player, defult_row1, defult_row2, defult_row3, defult_row4):
    global player_positions
    if drawn_card is None:
        return defult_row1, defult_row2, defult_row3, defult_row4, player_positions

    last_index = player_positions[current_player]

    
    for i in range(last_index + 1, len(board)):
        if board[i] == drawn_card:
           
            if last_index >= 0:
                clear_index = last_index * 2
                if current_player == 1:
                    row = list(defult_row1)
                    row[clear_index] = " "
                    row[0] = " "
                    defult_row1 = "".join(row)
                elif current_player == 2:
                    row = list(defult_row2)
                    row[clear_index] = " "
                    row[0] = " "
                    defult_row2 = "".join(row)
                elif current_player == 3:
                    row = list(defult_row3)
                    row[clear_index] = " "
                    row[0] = " "
                    defult_row3 = "".join(row)
                elif current_player == 4:
                    row = list(defult_row4)
                    row[clear_index] = " "
                    row[0] = " "
                    defult_row4 = "".join(row)
            
            elif last_index == -1:
                if current_player == 1:
                    row = list(defult_row1)
                    row[0] = " "
                    defult_row1 = "".join(row)
                elif current_player == 2:
                    row = list(defult_row2)
                    row[0] = " "
                    defult_row2 = "".join(row)
                elif current_player == 3:
                    row = list(defult_row3)
                    row[0] = " "
                    defult_row3 = "".join(row)
                elif current_player == 4:
                    row = list(defult_row4)
                    row[0] = " "
                    defult_row4 = "".join(row)

            
            player_positions[current_player] = i

            
            new_index = i * 2
            if current_player == 1:
                row = list(defult_row1)
                row[new_index] = "1"
                defult_row1 = "".join(row)
            elif current_player == 2:
                row = list(defult_row2)
                row[new_index] = "2"
                defult_row2 = "".join(row)
            elif current_player == 3:
                row = list(defult_row3)
                row[new_index] = "3"
                defult_row3 = "".join(row)
            elif current_player == 4:
                row = list(defult_row4)
                row[new_index] = "4"
                defult_row4 = "".join(row)
            break

    return defult_row1, defult_row2, defult_row3, defult_row4, player_positions

def restart_menu():
    while True:
        choice = input("Do you want to restart the game or go to the main menu or quit? (r/m/q): ").lower()
        if choice == "r":
            game_go()
        elif choice == "m":
            main()
        elif choice == "q":
            print("Thanks for playing!")
            exit()

def mainmenu():
    print("Welcome to Old Candy Land!")
    print("1. Start Game")
    print("2. Instructions")
    print("3. Quit")
    while True:
        choice = input("Enter your choice (1-3): ")
        if choice == "1":
            return
        elif choice == "2":
            print("Instructions:")
            print("Each player takes turns drawing cards from the deck.")
            print("If you draw a card that matches a color on the board, you move to the next occurrence of that color.")
            print("The first player to reach the end of the board wins!")
            print("You can choose to shuffle the deck instead of drawing a card.")
            print("Good luck and have fun!")
            continue_choice = input("Press Enter to return to the main menu...")
            mainmenu()
        elif choice == "3":
            print("Thanks for playing!")
            exit()

def main():
    mainmenu()
    game_go()

def game_go():
    global player_positions
    player_positions = {1: 0, 2: 0, 3: 0, 4: 0}
    global defult_row1, defult_row2, defult_row3, defult_row4
    defult_row1 = "1                             "
    defult_row2 = "2                             "
    defult_row3 = "3                             "
    defult_row4 = "4                             "

    decks, humans_in = get_background_information()
    board = generate_board()
    deck = generate_deck(decks)
    players = desiding_players(humans_in)

    current_player = 1
    running = True
    draw_board(board, deck, defult_row1, defult_row2, defult_row3, defult_row4)
    while running:
        drawn_card = turngo(players, deck, current_player)
        defult_row1, defult_row2, defult_row3, defult_row4, player_positions = update_board(
            board, drawn_card, current_player, defult_row1, defult_row2, defult_row3, defult_row4
        )
        draw_board(board, deck, defult_row1, defult_row2, defult_row3, defult_row4)
        if player_positions[current_player] >= len(board) - 1:
            print(f"Player {current_player} wins!")
            restart_menu()
        current_player += 1
        if current_player > len(players):
            current_player = 1
        input("Press Enter to continue...")

if __name__ == "__main__":
    main()
