import pygame

class WorldObject():
    def __init__(self,x,y,width,height,colour):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.x,self.y,self.width,self.height)
        self.colour = colour
    def draw(self,screen):
        pygame.draw.rect(screen, self.colour ,self.rect)