import pygame


class Block:
    def __init__(self, x, y, width, height, mass, velocity, color):
        self.x = float(x)
        self.y = float(y)
        self.width = width
        self.height = height
        self.mass = mass
        self.velocity = float(velocity)
        self.color = color

    @property
    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    def update(self, dt):
        self.x += self.velocity * dt

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
