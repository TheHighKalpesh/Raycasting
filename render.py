import pygame
from settings import *

class Render:
    def __init__(self,screen):
        self.screen = screen

    def renderAll(self,objects):
        self.screen.fill("black")
        for object in objects:
            object.render(self.screen)
        pygame.display.update()
