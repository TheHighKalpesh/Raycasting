import pygame
from settings import *
from player import Player
from render import Render
from map import Map
from ray import Ray

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Raycasting Game")

render = Render(screen)
map = Map()
player = Player(map)
ray = Ray(player,map)

def main():
    running = True
    clock = pygame.time.Clock()
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        player.checkKeys()
        ray.collision_with_wall()

        render.renderAll([ray])
        pygame.display.set_caption(str(clock.get_fps()))
        
    pygame.quit()

main()
