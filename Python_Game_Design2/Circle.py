import pygame
pygame.init()

X = 500
Y = 500
BLUE = (90, 90, 250)
RED = (255,23,23)
GREEN = (140, 250, 90)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (240, 255, 15)
NAVY_BLUE = (30, 0, 180)

DISPLAY = pygame.display.set_mode([X, Y])
pygame.display.set_caption('Spheres!')
running = True

while running:
    DISPLAY.fill(YELLOW)
    pygame.draw.circle(DISPLAY, WHITE, (100, 100), 50, 20)
    pygame.draw.circle(DISPLAY, NAVY_BLUE, (200, 200), 100)
    pygame.display.flip()