import pygame
import random

class Ball:
    SIZE = 15
    COLOR = (255, 255, 255)

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, self.SIZE, self.SIZE)
        self.vx = random.choice([-7, 7])
        self.vy = random.choice([-5, 5])

    def move(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        # Bounce off top/bottom
        if self.rect.top <= 0 or self.rect.bottom >= 600:
            self.vy = -self.vy

    def bounce(self):
        self.vx = -self.vx

    def reset(self, x, y):
        self.rect.x = x
        self.rect.y = y
        self.vx = random.choice([-7, 7])
        self.vy = random.choice([-5, 5])

    def draw(self, surface):
        pygame.draw.rect(surface, self.COLOR, self.rect)
