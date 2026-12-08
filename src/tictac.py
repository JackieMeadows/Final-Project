import pygame
import numpy as np
import time
from pathlib import Path

pygame.init()
display = pygame.display.set_mode((500, 500))
display.fill("black")
running = True

# X's and O's
x_img = pygame.image.load("X.png")
o_img = pygame.image.load("O.png")


# tracking filled positions
board = [['', '', ''],
         ['', '', ''],
         ['', '', ''],]

turn = 'X'

def game_board():
    #vertical
    pygame.draw.line(display, "green", pygame.Vector2(200, 100), pygame.Vector2(200, 400), 10)
    pygame.draw.line(display, "green", pygame.Vector2(300, 100), pygame.Vector2(300, 400), 10)

    #horizontal
    pygame.draw.line(display, "green", pygame.Vector2(100, 200), pygame.Vector2(400, 200), 10)
    pygame.draw.line(display, "green", pygame.Vector2(100, 300), pygame.Vector2(400, 300), 10)

def board_sections():
    #first row
    global top_left_box
    global top_mid_box
    global top_right_box

    #second row
    global mid_left_box
    global mid_mid_box
    global mid_right_box

    #third row
    global bottom_left_box
    global bottom_mid_box
    global bottom_right_box

    #first row
    top_left_box = pygame.Rect(100, 100, 100, 100)
    top_mid_box = pygame.Rect(200, 100, 100, 100)
    top_right_box = pygame.Rect(300, 100, 100, 100)

    #second row
    mid_left_box = pygame.Rect(100, 200, 100, 100)
    mid_mid_box = pygame.Rect(200, 200, 100, 100)
    mid_right_box = pygame.Rect(300, 200, 100, 100)

    #third row
    bottom_left_box = pygame.Rect(100, 300, 100, 100)
    bottom_mid_box = pygame.Rect(200, 300, 100, 100)
    bottom_right_box = pygame.Rect(300, 300, 100, 100)

def place_XO(mousex, mousey):
    position = (mousex, mousey)

    if turn == 'X':
        display.blit(x_img, position)
    elif turn == 'O':
        display.blit(o_img, position)

def inside_or_not(section, mousex, mousey):
    return section.collidepoint(mousex, mousey)

def alternate_turns():
    global turn
    turn = 'O' if turn == 'X' else 'X'

def board_reset():
    display.fill("black")
    game_board()
    board_sections()
    global board

    board = [['', '', ''],
             ['', '', ''],
             ['', '', ''],]

def player_turn():
    display.fill("black", (90, 420, 320, 50))
    font_path = Path(__file__).resolve().parent / "PixelText.ttf"
    font = pygame.font.Font(str(font_path), 30)
    text = font.render(f"Player {turn}'s turn", True, "green")
    display.blit(text, (100, 430))
    

def text_display(win_or_draw, player, win_info):
    display.fill("black", (90, 420, 320, 50))
    display_text = ''
    
    if win_or_draw == "win":
        display_text = f"{player} Won!"
        strike(win_info)
    elif win_or_draw == "draw":
        display_text = "This game is a draw!"

    font_path = Path(__file__).resolve().parent / "PixelText.ttf"
    font = pygame.font.Font(str(font_path), 30)
    text = font.render(display_text, True, "green")

    display.blit(text, (100, 430))
    pygame.display.update()
    time.sleep(3)
    board_reset()

def calc_mid_coords(row_col_num):
    return (row_col_num + 1) * 100 + 50

def strike(win_info):
    if win_info["row_col_win"] == "row":
        y_coord = calc_mid_coords(win_info["row_col_num"])
        pygame.draw.line(display, "red", pygame.Vector2(100, y_coord), pygame.Vector2(400, y_coord), 5)
    elif win_info["row_col_win"] == "col":
        x_coord = calc_mid_coords(win_info["row_col_num"])
        pygame.draw.line(display, "red", pygame.Vector2(x_coord, 100), pygame.Vector2(x_coord, 400), 5)
    elif win_info["row_col_win"] == "main":
        pygame.draw.line(display, "red", pygame.Vector2(100, 100), pygame.Vector2(400, 400), 5)
    elif win_info["row_col_win"] == "off":
        pygame.draw.line(display, "red", pygame.Vector2(400, 100), pygame.Vector2(100, 400), 5)

def who_won():
    board_array = np.array(board)
    winner = ''
    win_info = {
        "row_col_num": -1,
        "row_col_win": ""
    }

    #horizontal win
    for row in range(0, 3):
        if winner: break

        if(len(set(board_array[row,:])) == 1 and set(board_array[row, :]) != {''}):
            winner = board_array[row, 0]
            win_info["row_col_num"] = row
            win_info["row_col_win"] = "row"

    #vertical win
    for col in range(0,3):
        if winner: break

        if(len(set(board_array[:, col])) == 1 and set(board_array[:, col]) != {''}):
            winner = board_array[0, col]
            win_info["row_col_num"] = col
            win_info["row_col_win"] = "col"

    #diagonal win
    main_diagonal = board_array.diagonal()
    off_diagonal = np.fliplr(board_array).diagonal()

    if (len(set(main_diagonal)) == 1 and set(main_diagonal) != {''}):
        winner = main_diagonal[0]
        win_info["row_col_win"] = "main"
    elif(len(set(off_diagonal)) == 1 and set(off_diagonal) != {''}):
        winner = off_diagonal[0]
        win_info["row_col_win"] = "off"

    full_board = True if '' not in board_array.flatten() else False

    if full_board and not winner:
        #draw
        text_display("draw", "", {})
        return True

    if winner:
        text_display("win", winner, win_info)
        return True

    return False

game_board()
board_sections()

while running:
    font_path = Path(__file__).resolve().parent / "PixelText.ttf"
    font = pygame.font.Font(str(font_path), 50)
    text = font.render("Tic-Tac-Toe", True, "green")
    display.blit(text, (120, 20))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousex = event.pos[0]
            mousey = event.pos[1]

            marked = False

            #placing X's or O's
            if inside_or_not(top_left_box, mousex, mousey) and not board[0][0]:
                place_XO(top_left_box.x, top_left_box.y)
                board[0][0] = turn
                marked = True

            elif inside_or_not(top_mid_box, mousex, mousey) and not board[0][1]:
                place_XO(top_mid_box.x, top_mid_box.y)
                board[0][1] = turn
                marked = True


            elif inside_or_not(top_right_box, mousex, mousey) and not board[0][2]:
                place_XO(top_right_box.x, top_right_box.y)
                board[0][2] = turn
                marked = True


            elif inside_or_not(mid_left_box, mousex, mousey) and not board[1][0]:
                place_XO(mid_left_box.x, mid_left_box.y)
                board[1][0] = turn
                marked = True

            elif inside_or_not(mid_mid_box, mousex, mousey) and not board[1][1]:
                place_XO(mid_mid_box.x, mid_mid_box.y)
                board[1][1] = turn
                marked = True

            elif inside_or_not(mid_right_box, mousex, mousey) and not board[1][2]:
                place_XO(mid_right_box.x, mid_right_box.y)
                board[1][2] = turn
                marked = True


            elif inside_or_not(bottom_left_box, mousex, mousey) and not board[2][0]:
                place_XO(bottom_left_box.x, bottom_left_box.y)
                board[2][0] = turn
                marked = True

            elif inside_or_not(bottom_mid_box, mousex, mousey) and not board[2][1]:
                place_XO(bottom_mid_box.x, bottom_mid_box.y)
                board[2][1] = turn
                marked = True

            elif inside_or_not(bottom_right_box, mousex, mousey) and not board[2][2]:
                place_XO(bottom_right_box.x, bottom_right_box.y)
                board[2][2] = turn
                marked = True
            
            if marked:
                who_won()
                alternate_turns()

    player_turn()
    pygame.display.update()

pygame.quit()