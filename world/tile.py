import pygame

class Tile():
    def __init__(self, x, y , width, height, terrain, walkable, colour):
        self.x = x
        self.y = y
        self.width = width
        self.height  = height
        self.terrain = terrain
        self.walkable = walkable
        self.rect = pygame.Rect(self.x,self.y,self.width,self.height)
        self.colour = colour

    def draw(self,screen):
        pygame.draw.rect(screen, self.colour, self.rect)