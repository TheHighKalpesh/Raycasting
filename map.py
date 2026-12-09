import pygame
from settings import *

class Map:
    def __init__(self):
        self.map = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 1],
    [1, 0, 1, 1, 1, 0, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
    ]
        self.tileSize = HEIGHT // 8

    def render(self, screen):
        for i in range(len(self.map)):
            for j in range(len(self.map[i])):
                if self.map[i][j] == 1:
                    rect = pygame.Rect(j * self.tileSize,i * self.tileSize,self.tileSize - 1,self.tileSize - 1)
                    pygame.draw.rect(screen,"black",rect)
                else:
                    rect = pygame.Rect(j * self.tileSize,i * self.tileSize,self.tileSize - 1,self.tileSize - 1)
                    pygame.draw.rect(screen,"violet",rect)
