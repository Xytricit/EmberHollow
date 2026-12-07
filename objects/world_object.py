import pygame

class WorldObject():
    def __init__(self,x,y,width,height,colour,terrain):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.x,self.y,self.width,self.height)
        self.colour = colour
        self.terrain = terrain
    def draw(self,screen,camera_offset=(0,0)):
        offset_x, offset_y = camera_offset
        screen_rect = self.rect.move(-offset_x, -offset_y)
        pygame.draw.rect(screen, self.colour, screen_rect)

    def collided(self):
        pass