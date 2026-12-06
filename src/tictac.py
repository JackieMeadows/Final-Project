import pygame

pygame.init()
display = pygame.display.set_mode((500, 500))
display.fill("black")
running = True

def game_board():
    #vertical
    pygame.draw.line(display, "green", pygame.Vector2(200, 100), pygame.Vector2(200, 400), 10)
    pygame.draw.line(display, "green", pygame.Vector2(300, 100), pygame.Vector2(300, 400), 10)

    #horizontal
    pygame.draw.line(display, "green", pygame.Vector2(100, 200), pygame.Vector2(400, 200), 10)
    pygame.draw.line(display, "green", pygame.Vector2(100, 300), pygame.Vector2(400, 300), 10)

game_board()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            pass

    pygame.display.update()

pygame.quit()