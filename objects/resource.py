from objects.world_object import WorldObject
import pygame

class Resource(WorldObject):
    def __init__(self,x,y,width,height,colour,terrain,drops):
        super().__init__(x,y,width,height,colour,terrain)
        self.drops = drops



