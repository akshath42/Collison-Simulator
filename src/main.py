import pygame
from itertools import combinations
from pathlib import Path
from sys import exit

from block import Block
from physics import detect_collision, resolve_collision, resolve_wall_collision
from ui import SetupScreen

SCREEN_W, SCREEN_H = 800, 400
FPS = 60
BG = (30, 30, 30)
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
paused = False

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
                paused = False
                state = "SIMULATION"
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                setup = SetupScreen((SCREEN_W, SCREEN_H), font, title_font, last_values)
                paused = False
                state = "SETUP"
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                paused = not paused

    screen.fill(BG)

    if state == "SETUP":
        setup.draw(screen)
    else:
        if not paused:
            for b in blocks:
                b.update(dt)
                resolve_wall_collision(b, 0, SCREEN_W)

            for a, b in combinations(blocks, 2):
                if detect_collision(a, b):
                    resolve_collision(a, b)

        for b in blocks:
            b.draw(screen)

        if paused:
            label = title_font.render("PAUSED", True, (235, 235, 235))
            screen.blit(label, ((SCREEN_W - label.get_width()) // 2,
                                (SCREEN_H - label.get_height()) // 2))

        hint = font.render("Space: pause   R: reset", True, (160, 160, 160))
        screen.blit(hint, (10, SCREEN_H - hint.get_height() - 6))

    pygame.display.update()
