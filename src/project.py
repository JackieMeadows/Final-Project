import pygame
import numpy as np
import time
from pathlib import Path

display = pygame.display.set_mode((500, 500))

def game_board():
    #vertical
    pygame.draw.line(display, "green", pygame.Vector2(200, 100), pygame.Vector2(200, 400), 10)
    pygame.draw.line(display, "green", pygame.Vector2(300, 100), pygame.Vector2(300, 400), 10)

    #horizontal
    pygame.draw.line(display, "green", pygame.Vector2(100, 200), pygame.Vector2(400, 200), 10)
    pygame.draw.line(display, "green", pygame.Vector2(100, 300), pygame.Vector2(400, 300), 10)

def calc_mid_coords(row_col_num):
    return (row_col_num + 1) * 100 + 50

def inside_or_not(section, mousex, mousey):
    return section.collidepoint(mousex, mousey)

if __name__ == "__main__":
    main()