import pygame

class Player:
    def __init__(self,x,y,width,height,speed,health,hunger,thirst,temperature):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed
        self.health = health
        self.hunger = hunger
        self.thirst = thirst
        self.temperature = temperature
        self.rect = pygame.Rect(self.x,self.y,self.width,self.height)

    def draw(self,screen,camera_offset=(0,0)):
        offset_x, offset_y = camera_offset
        screen_rect = self.rect.move(-offset_x, -offset_y)
        pygame.draw.rect(screen, (255, 0, 0), screen_rect)