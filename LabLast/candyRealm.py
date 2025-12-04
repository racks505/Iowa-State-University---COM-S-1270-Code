# Candy Realm
# Noah Sauer COMS 1270
# Made with Pygame, Python and Asprite.
# This is a game like candy land where you draw cards from a deck and move across a board to reach the finish
# you can play against other humans or AIs
# I added gambling where player1 can bet on rounds and the money amount is saved even if you quit the game
# All sprites made by me in Asprite
# No copywrite connection to candy land intended
# Sprites in /images folder
# https://www.youtube.com/watch?v=waY3LfJhQLY / helped with a lot of the game setup for handling everything and loading visuals 
# https://www.youtube.com/watch?v=qCA7FBwKOgI / helped with buttons and mouse clicks for my use case
# https://www.youtube.com/watch?v=blLLtdv4tvo / additonal help with game structure
# https://imageonline.io/find-coordinates-of-image/ / helped get coordinates of board spots
# https://www.youtube.com/watch?v=Rvcyf4HsWiw / helped with getting number input from player

# I added more comments then I normally do becaues I know making this game with visuals/pygame was proably outside the scope of the expectations for the assignment.



import pygame # for the game visuals and input handling and some game logic
import sys # for quiting the game as well as loading and saving files and getting the image paths and system time.
import random # for AIs turns and shuffling deck
import time # for player switching on same spot and adding delay for the AIs moves
# import os / didnt need anymore 

# Pygame setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Candy Realm")
font = pygame.font.SysFont("arial", 24)

# loading and scaling images so I can fit them later
def load_and_scale(path, size):
    img = pygame.image.load(path).convert_alpha()
    return pygame.transform.scale(img, size)

# loading the file with the gambling money amount on it
def load_money():
    try:
        with open("images/globaldata.txt","r") as f:
            return int(f.read().strip())
    except:
        return 0

# saving the money amount to the file
def save_money(amount):
    with open("images/globaldata.txt","w") as f:
        f.write(str(amount))

money = load_money()
gamble_amount = 0


board_img = load_and_scale("images/board-export.png", (WIDTH, HEIGHT)) # game board
color_sprites = { # color cards / orignally were taller then wide but scaled them to be a square to fit better
    "R": load_and_scale("images/Red.png", (50,50)),
    "B": load_and_scale("images/Blue.png", (50,50)),
    "G": load_and_scale("images/Green.png", (50,50)),
    "O": load_and_scale("images/Orange.png", (50,50)),
    "P": load_and_scale("images/Purple.png", (50,50))
}
player_sprites = [ # player icons / orignally are 32x32 but I scaled them to 40x40 to fit better
    load_and_scale("images/player1.png", (40,40)),
    load_and_scale("images/player2.png", (40,40)),
    load_and_scale("images/player3.png", (40,40)),
    load_and_scale("images/player4.png", (40,40))
]

# x,y,color for each spot on the board
# got them with https://imageonline.io/find-coordinates-of-image/
board_coords_raw = [
    (68,460,"R"), (117,452,"B"), (161,447,"P"), (211,430,"G"), (249,426,"R"),
    (282,423,"O"), (328,412,"B"), (359,410,"G"), (399,402,"R"), (428,375,"O"),
    (408,335,"R"), (366,332,"O"), (325,330,"P"), (295,312,"R"), (261,319,"G"),
    (234,315,"P"), (192,309,"B"), (140,308,"O"), (105,298,"R"), (88,252,"G"),
    (85,212,"B"), (77,171,"P"), (70,136,"R"), (100,122,"G"), (135,106,"P"),
    (167,95,"B"), (202,89,"R"), (242,81,"O"), (284,75,"B"), (331,64,"G"),
    (369,62,"R"), (413,59,"O")
]

# scaling coordinates to fit the window size because the board is 512x512 originally
scale_x = WIDTH / 512
scale_y = HEIGHT / 512
coords_scaled = [(int(x*scale_x), int(y*scale_y), c) for x,y,c in board_coords_raw]

# organizing spots by color
color_dicts = {"R":[], "B":[], "G":[], "O":[], "P":[]}
for i,(x,y,c) in enumerate(coords_scaled):
    color_dicts[c].append((x,y))

# the buttons backgrounds
draw_btn = pygame.Rect(600,500,80,40)
shuffle_btn = pygame.Rect(700,500,80,40)
quit_btn = pygame.Rect(650,550,80,40)

# game variables
players_total = 4
human_count = 1
deck_count = 1
deck_colors = []
player_positions = [0]*4
current_player = 0
drawn_card = None
bot_text = ""
winner = None

# making the deck based on the amount of decks chosen
def make_deck():
    global deck_colors
    deck_colors = []
    for i in range(deck_count):
        deck_colors.extend(["R","B","G","O","P"])
    random.shuffle(deck_colors)

# drawing the board
def draw_board():
    screen.blit(board_img,(0,0))

# def draw_players():
#    for i,pos_idx in enumerate(player_positions):
#        if pos_idx >= len(coords_scaled):
#            pos_idx = len(coords_scaled)-1
#        x,y,c = coords_scaled[pos_idx]
#        screen.blit(player_sprites[i], (x-20,y-20))
# old drew players function incase I couldnt figure out how to toggle the players on the same spot

# setup for toggling players on same spot
last_toggle_time = 0
toggle_index = 0

# new draw players function with toggling
def draw_players():
    global last_toggle_time, toggle_index
    current_time = time.time()
    if current_time - last_toggle_time >= 1: 
        toggle_index += 1
        last_toggle_time = current_time

    positions_dict = {}
    for i, pos_idx in enumerate(player_positions):
        if pos_idx >= len(coords_scaled):
            pos_idx = len(coords_scaled) - 1
        x, y, c = coords_scaled[pos_idx]
        positions_dict.setdefault((x, y), []).append(i)

    for pos, players_here in positions_dict.items():
        x, y = pos
        if len(players_here) == 1:
            screen.blit(player_sprites[players_here[0]], (x-20, y-20))
        else:
            index_to_draw = toggle_index % len(players_here)
            screen.blit(player_sprites[players_here[index_to_draw]], (x-20, y-20))




# drawing the deck of cards on the board
def draw_deck():
    deck_x, deck_y = WIDTH-150, 150
    max_show = 8  
    offset = 15   
    top_offset_x = -10  
    top_offset_y = -10   
    top_scale = 60       

    for i in range(min(len(deck_colors), max_show)-1, -1, -1):
        y_pos = deck_y + i * offset
        card = deck_colors[i]
        if i == 0:  
            card_img = pygame.transform.scale(color_sprites[card], (top_scale, top_scale))
            screen.blit(card_img, (deck_x + top_offset_x, y_pos + top_offset_y))
        else:
            screen.blit(color_sprites[card], (deck_x, y_pos))



# drawing the buttons and text
def draw_buttons():
    pygame.draw.rect(screen,(200,200,200),draw_btn)
    pygame.draw.rect(screen,(200,200,200),shuffle_btn)
    pygame.draw.rect(screen,(200,200,200),quit_btn)
    screen.blit(font.render("Draw",True,(0,0,0)),(draw_btn.x+10,draw_btn.y+5))
    screen.blit(font.render("Shuffle",True,(0,0,0)),(shuffle_btn.x+5,shuffle_btn.y+5))
    screen.blit(font.render("Quit",True,(0,0,0)),(quit_btn.x+15,quit_btn.y+5))
    screen.blit(font.render(bot_text,True,(255,0,0)),(50,50))
    screen.blit(font.render(f"Turn: Player {current_player+1}",True,(0,255,0)),(50,80))




# moving the player based on drawn card
def move_player(player_idx, color):
    idx = player_positions[player_idx]
    spots = color_dicts[color]
    for s in spots:
        spot_idx = coords_scaled.index((s[0],s[1],color))
        if spot_idx > idx:
            player_positions[player_idx] = spot_idx
            return
    player_positions[player_idx] = coords_scaled.index((spots[-1][0],spots[-1][1],color))

# humans turn when player is human
def human_turn(mouse_pos, clicked):
    global current_player, drawn_card, bot_text
    if draw_btn.collidepoint(mouse_pos) and clicked and deck_colors:
        drawn_card = deck_colors.pop(0)
        move_player(current_player, drawn_card)
        deck_colors.append(drawn_card)
        bot_text = f"Player {current_player+1} drew {drawn_card}"
        check_winner()
        next_turn()
    elif shuffle_btn.collidepoint(mouse_pos) and clicked:
        random.shuffle(deck_colors)
        bot_text = f"Player {current_player+1} shuffled deck"
        next_turn()
    elif quit_btn.collidepoint(mouse_pos) and clicked:
        pygame.quit()
        sys.exit()

computer_wait_start = None




# computer turn when player is AI
def computer_turn():
    global current_player, drawn_card, bot_text, computer_wait_start
    if computer_wait_start is None:
        computer_wait_start = pygame.time.get_ticks()
        return  
    elapsed = pygame.time.get_ticks() - computer_wait_start # added delay for realism
    if elapsed >= 1000:  
        if random.random() < 1/4: # did a lot of testing to find a good shuffle rate
            random.shuffle(deck_colors)
            bot_text = f"Player {current_player+1} shuffled the deck"
        else:
            if deck_colors:
                drawn_card = deck_colors.pop(0)
                move_player(current_player, drawn_card)
                deck_colors.append(drawn_card)
                bot_text = f"Player {current_player+1} drew {drawn_card}"
        check_winner()
        next_turn()
        computer_wait_start = None  

# moving to the next turn
def next_turn():
    global current_player
    current_player += 1
    if current_player >= players_total:
        current_player = 0


# checking for a winner
def check_winner():
    global winner
    if player_positions[current_player] >= len(coords_scaled)-1:
        winner = current_player+1

# getting number input from player and making sure its valid
# https://www.youtube.com/watch?v=Rvcyf4HsWiw helped with this function
def get_number(prompt,minv,maxv):
    input_str = ""
    getting = True
    while getting:
        screen.fill((255,255,255))
        screen.blit(font.render(prompt+input_str,True,(0,0,0)),(50,200))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_RETURN:
                    if input_str.isdigit() and minv<=int(input_str)<=maxv:
                        return int(input_str)
                elif event.key==pygame.K_BACKSPACE:
                    input_str = input_str[:-1]
                else:
                    if event.unicode.isdigit():
                        input_str += event.unicode




# visual prompt for getting number input
def get_number_screen(prompt,minv,maxv):
    input_str = ""
    getting = True
    while getting:
        screen.fill((255,255,255))
        screen.blit(font.render(prompt,True,(0,0,0)),(50,200))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                return


# the main menu screen
def menu_screen():
    global human_count, deck_count, player_positions, current_player, winner, bot_text, money, gamble_amount
    player_positions = [0]*4
    current_player = 0
    winner = None
    bot_text = ""
    while True:
        screen.fill((255,255,255))
        screen.blit(font.render("Candy Realm",True,(0,0,0)),(WIDTH//2-80,100))
        screen.blit(font.render("[P]lay  [I]nstructions  [Q]uit",True,(0,0,0)),(WIDTH//2-120,200))
        screen.blit(font.render(f"Money: ${money}", True, (0,128,0)), (WIDTH//2-70, 250))
        screen.blit(font.render("Made By Noah Sauer For COMS 1270",True,(0,0,0)),(WIDTH//2-170,300))
        screen.blit(font.render("Sprites Made in Asprite",True,(0,0,0)),(WIDTH//2-120,400))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_q:
                    pygame.quit()
                    sys.exit()
                if event.key==pygame.K_i:
                    instructions_screen()
                if event.key==pygame.K_p:
                    human_count = get_number("Number of human players (1-4): ",1,4)
                    deck_count = get_number("Number of decks (1-5): ",1,5)
                    get_number_screen(f"You have ${money}. Press Enter.",0,9999999)
                    gamble_amount = get_number("How much would you like to gamble? ",0,money)
                    money -= gamble_amount
                    save_money(money)
                    make_deck()
                    return "play"




# the instructions screen duh
def instructions_screen():
    instr_running = True
    while instr_running:
        screen.fill((255,255,255))
        lines = ["Candy Realm (No Copywrite Connection)", "Draw cards and move across the board.", 
                 "Buttons: Draw, Shuffle, Quit", "Press any key to return"]
        for i,line in enumerate(lines):
            screen.blit(font.render(line,True,(0,0,0)),(50,50+30*i))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                instr_running=False




# the win screen duh
def win_screen():
    global winner, money, gamble_amount

    if winner == 1: 
        money += gamble_amount * 2
    else:
        pass

    save_money(money)
    while True:
        screen.fill((255,255,255))
        screen.blit(font.render(f"Player {winner} wins!",True,(255,0,0)),(WIDTH//2-80,HEIGHT//2-50))
        screen.blit(font.render("[M]ain Menu               [Q]uit", True, (0,0,0)), (WIDTH//2-150, HEIGHT//2))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    return "menu"
                if event.key == pygame.K_p:
                    return "play"
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()



# the main game loop
def main_game():
    global current_player, winner
    clock = pygame.time.Clock()
    while True:
        clicked = False
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.MOUSEBUTTONDOWN:
                clicked=True
        mouse_pos = pygame.mouse.get_pos()
        screen.fill((0,0,0))
        draw_board()
        draw_players()
        draw_deck()
        draw_buttons()
        if winner:
            return  
        elif current_player<human_count:
            human_turn(mouse_pos,clicked)
        else:
            computer_turn()
        pygame.display.update()
        clock.tick(60)

# main / homebase
def main():
    next_screen = "menu"
    while True:
        if next_screen == "menu":
            next_screen = menu_screen()
        elif next_screen == "play":
            main_game()
            next_screen = win_screen()
        elif next_screen == "quit":
            pygame.quit()
            sys.exit()






if __name__== "__main__":
    main()
