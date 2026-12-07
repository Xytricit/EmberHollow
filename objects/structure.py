from objects.world_object import WorldObject
import pygame

class Structure(WorldObject):
    def __init__(self,x,y,width,height,colour,terrain):
        super().__init__(x,y,width,height,colour,terrain)
        
