import pygame

class Paddle:
    WIDTH = 10
    HEIGHT = 120
    COLOR = (255, 255, 255)

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, self.WIDTH, self.HEIGHT)

    def move(self, dy):
        self.rect.y += dy
        # Keep paddle on screen
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600

    def draw(self, surface):
        pygame.draw.rect(surface, self.COLOR, self.rect)
