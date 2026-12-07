import pygame
from settings import TILE_SIZE

class Chunk:
    def __init__(self, x, y, biome):
        self.x = x
        self.y = y
        self.biome = biome
        self.ground_grid = []
        self.object_grid = []
        self.rect = pygame.Rect(self.x * TILE_SIZE,self.y * TILE_SIZE,16 * TILE_SIZE,9 * TILE_SIZE)