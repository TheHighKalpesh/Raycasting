import pygame
import math
from settings import *


class Player:
    def __init__(self,map):
        self.x = 100
        self.y = 100
        self.rotation = 0
        self.rotationSpeed = 2.5
        self.linerVel = 2
        self.radius = 10
        self.color = "yellow"
        self.map = map
    
    #Check Collisions With Walls
    def collision_with_wall(self):
        player_rect = pygame.Rect(self.x,self.y,self.radius,self.radius)
        for i in range(len(self.map.map)):
            for j in range(len(self.map.map[i])):
                if self.map.map[i][j] == 1:
                    rect = pygame.Rect(j * self.map.tileSize,i * self.map.tileSize,self.map.tileSize,self.map.tileSize)
                    if player_rect.colliderect(rect):
                        return -1
        return 1

    #Renders the player
    def render(self,screen):
        pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)
        
    #Controls
    def checkKeys(self):
        keys = pygame.key.get_pressed()
        dx = math.cos(math.radians(self.rotation)) * self.linerVel
        dy = math.sin(math.radians(self.rotation)) * self.linerVel
        if keys[pygame.K_w]:
            self.x += dx
            self.y += dy
            nx,ny = dx * self.collision_with_wall(),dy * self.collision_with_wall()
            self.x += nx
            self.y += ny
        if keys[pygame.K_s]:
            self.x -= dx
            self.y -= dy
            nx,ny = dx * self.collision_with_wall(),dy * self.collision_with_wall()
            self.x -= nx
            self.y -= ny
        if keys[pygame.K_a]:
            self.rotation -= self.rotationSpeed
        if keys[pygame.K_d]:
            self.rotation += self.rotationSpeed
