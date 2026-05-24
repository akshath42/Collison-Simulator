import pygame
from itertools import combinations
from sys import exit

from block import Block
from physics import detect_collision, resolve_collision

SCREEN_W, SCREEN_H = 800, 400
FPS = 60
BG = (30, 30, 30)
COLLIDE_COLOR = (255, 255, 255)
BASELINE_Y = 250

pygame.init()
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption('Collision simulator')
clock = pygame.time.Clock()

block1 = Block(x=150, y=BASELINE_Y, width=80,  height=80,
               mass=1.0, velocity=120, color=(220, 80, 80))
block2 = Block(x=500, y=BASELINE_Y, width=120, height=120,
               mass=5.0, velocity=-60, color=(80, 140, 220))
blocks = [block1, block2]

while True:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    for b in blocks:
        b.update(dt)
        b.clamp(0, SCREEN_W)

    colliding = set()
    for a, b in combinations(blocks, 2):
        if detect_collision(a, b):
            resolve_collision(a, b)
            colliding.add(a)
            colliding.add(b)

    screen.fill(BG)
    for b in blocks:
        if b in colliding:
            pygame.draw.rect(screen, COLLIDE_COLOR, b.rect)
        else:
            b.draw(screen)
    pygame.display.update()
