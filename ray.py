import pygame
import math
from settings import *

class Ray:
    def __init__(self,player,map):
        self.player = player
        self.angle = player.rotation - (FOV / 2)
        self.map = map
        self.points = []
        self.rotation = self.player.rotation - (FOV / 2)
        self.max_depth = WIDTH
        self.projected_plane_distance = (WIDTH / 2) / math.tan(math.radians(FOV / 2)) 
        
    def collision_with_wall(self):
        self.points.clear()
        angle = self.player.rotation - (FOV / 2)
        for i in range(FOV):
            collide_x = self.player.x
            collide_y = self.player.y
            rotation = angle + i
            step_size = 1  
            for depth in range(self.max_depth):
                collide_x += math.cos(math.radians(rotation)) * step_size
                collide_y += math.sin(math.radians(rotation)) * step_size
                
                row = int(collide_y // self.map.tileSize)
                col = int(collide_x // self.map.tileSize)

                if 0 <= row < len(self.map.map) and 0 <= col < len(self.map.map[0]):
                    if self.map.map[row][col] == 1:
                        self.points.append((collide_x, collide_y,rotation))
                        break
                else:
                    break  # ray went out of bounds
    
    def render(self,screen):
        j = 0
        for i in self.points:
            #pygame.draw.line(screen,"red",(self.player.x,self.player.y),i)

            #Cast wall heights
            distance = math.sqrt(math.pow(self.player.x - i[0],2) + math.pow(self.player.y - i[1],2))
            distance *= math.cos(math.radians(self.player.rotation - i[2]))
            project_wall_height = (64 / distance) * self.projected_plane_distance
            rect = pygame.Rect(j * (WIDTH / FOV),(HEIGHT / 2) - (project_wall_height / 2),WIDTH/FOV,project_wall_height)
            
            # Calculate brightness
            shade = 255 - min(255, int(distance * 0.5))
            color = (shade, shade, shade) 
            
            pygame.draw.rect(screen,color,rect)
            j += 1

            
    

        