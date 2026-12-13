import pygame

class Player:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.color = (255, 0, 0)  # Red color

    def draw(self, surface):
        # pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))
        pygame.draw.circle(surface, self.color, (self.x + self.width // 2, self.y + self.height // 2), self.width // 2)

    def move(self, dx, dy):
        self.x += dx
        self.y += dy