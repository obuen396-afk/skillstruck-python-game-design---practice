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
pygame.display.set_caption('Triangles!')
running = True

while running:
    DISPLAY.fill(BLACK)
    pygame.draw.polygon(DISPLAY, WHITE, [[300, 300], [200, 300], [250, 200]], 15)
    pygame.draw.polygon(DISPLAY, WHITE, [[100, 100], [100, 200], [300, 150]])
    pygame.display.flip()