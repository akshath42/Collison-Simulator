import pygame
from itertools import combinations
from pathlib import Path
from sys import exit

from block import Block
from physics import detect_collision, resolve_collision
from ui import SetupScreen

SCREEN_W, SCREEN_H = 800, 400
FPS = 60
BG = (30, 30, 30)
COLLIDE_COLOR = (255, 255, 255)
BASELINE_Y = 250

pygame.init()
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption('Collision simulator')
clock = pygame.time.Clock()

FONT_PATH = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "Orbitron-VariableFont_wght.ttf"
if FONT_PATH.exists():
    font = pygame.font.Font(str(FONT_PATH), 18)
    title_font = pygame.font.Font(str(FONT_PATH), 28)
else:
    font = pygame.font.SysFont(None, 22)
    title_font = pygame.font.SysFont(None, 34)


def make_blocks(values):
    m1, v1, m2, v2 = values
    return [
        Block(x=150, y=BASELINE_Y, width=100, height=100,
              mass=m1, velocity=v1, color=(220, 80, 80)),
        Block(x=500, y=BASELINE_Y, width=100, height=100,
              mass=m2, velocity=v2, color=(80, 140, 220)),
    ]


last_values = (1.0, 120.0, 5.0, -60.0)
state = "SETUP"
setup = SetupScreen((SCREEN_W, SCREEN_H), font, title_font, last_values)
blocks = []

while True:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if state == "SETUP":
            result = setup.handle_event(event)
            if result is not None:
                last_values = result
                blocks = make_blocks(result)
                state = "SIMULATION"
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                setup = SetupScreen((SCREEN_W, SCREEN_H), font, title_font, last_values)
                state = "SETUP"

    screen.fill(BG)

    if state == "SETUP":
        setup.draw(screen)
    else:
        for b in blocks:
            b.update(dt)
            b.clamp(0, SCREEN_W)

        colliding = set()
        for a, b in combinations(blocks, 2):
            if detect_collision(a, b):
                resolve_collision(a, b)
                colliding.add(a)
                colliding.add(b)

        for b in blocks:
            if b in colliding:
                pygame.draw.rect(screen, COLLIDE_COLOR, b.rect)
            else:
                b.draw(screen)

        hint = font.render("R: reset", True, (160, 160, 160))
        screen.blit(hint, (10, SCREEN_H - hint.get_height() - 6))

    pygame.display.update()
