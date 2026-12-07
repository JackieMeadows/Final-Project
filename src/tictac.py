import pygame

pygame.init()
display = pygame.display.set_mode((500, 500))
display.fill("black")
running = True

# X's and O's
x_img = pygame.image.load("X.png")
o_img = pygame.image.load("O.png")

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
    top_mid_box = pygame.Rect(200, 200, 100, 100)
    top_right_box = pygame.Rect(300, 100, 100, 100)

    #second row
    mid_left_box = pygame.Rect(100, 200, 100, 100)
    mid_mid_box = pygame.Rect(200, 200, 100, 100)
    mid_right_box = pygame.Rect(300, 200, 100, 100)

    #third row
    bottom_left_box = pygame.Rect(100, 300, 100, 100)
    bottom_mid_box = pygame.Rect(200, 200, 100, 100)
    bottom_right_box = pygame.Rect(300, 300, 100, 100)

def place_XO(mousex, mousey):
    position = (mousex, mousey)

    if turn == 'X':
        display.blit(x_img, position)
    elif turn == 'O':
        display.blit(o_img, position)

def inside_or_not(section, mousex, mousey):
    return section.collidepoint(mousex, mousey)

game_board()
board_sections()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousex = event.pos[0]
            mousey = event.pos[1]

            #placing X's or O's
            if inside_or_not(top_left_box, mousex, mousey):
                place_XO(top_left_box.x, top_left_box.y)

            elif inside_or_not(top_mid_box, mousex, mousey):
                place_XO(top_mid_box.x, top_mid_box.y)

            elif inside_or_not(top_right_box, mousex, mousey):
                place_XO(top_right_box.x, top_right_box.y)


            elif inside_or_not(mid_left_box, mousex, mousey):
                place_XO(mid_left_box.x, mid_left_box.y)

            elif inside_or_not(mid_mid_box, mousex, mousey):
                place_XO(mid_mid_box.x, mid_mid_box.y)

            elif inside_or_not(mid_right_box, mousex, mousey):
                place_XO(mid_right_box.x, mid_right_box.y)


            elif inside_or_not(bottom_left_box, mousex, mousey):
                place_XO(bottom_left_box.x, bottom_left_box.y)

            elif inside_or_not(bottom_mid_box, mousex, mousey):
                place_XO(bottom_mid_box.x, bottom_mid_box.y)

            elif inside_or_not(bottom_right_box, mousex, mousey):
                place_XO(bottom_right_box.x, bottom_right_box.y)

            turn = 'O' if turn == 'X' else 'X'


    pygame.display.update()

pygame.quit()