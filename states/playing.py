from states.state import State
from world.tile import Tile
from settings import TILE_SIZE
from entities.player import Player
from rendering.camera import Camera
from rendering.renderer import Renderer
import pygame

terrain_grid = [
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "sand", "sand", "sand", "sand", "grass", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "sand",
        "grass", "grass", "grass", "grass", "sand", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "sand",
        "grass", "grass", "grass", "grass", "sand", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "sand", "grass", "grass", "sand", "grass", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "grass", "sand", "sand", "grass", "grass", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
    ],
    [
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
        "grass", "grass", "grass", "grass", "grass", "grass", "grass", "grass",
    ],
]


TERRAIN_PROPERTIES = {
    "grass": (True, (34, 139, 34)),
    "sand": (True, (237, 201, 175)),
}


class Playing(State):
    def __init__(self):
        self.player = Player(500,500,40,80,3,100,20,20,37)
        self.camera = Camera()
        self.renderer = Renderer()
        self.tiles = []
        for row, terrain_row in enumerate(terrain_grid):
            for column, terrain in enumerate(terrain_row):
                walkable, colour = TERRAIN_PROPERTIES[terrain]
                self.tiles.append(
                    Tile(
                        column * TILE_SIZE,
                        row * TILE_SIZE,
                        TILE_SIZE,
                        TILE_SIZE,
                        terrain,
                        walkable,
                        colour,
                    )
                )

    def handle_events(self, events):
        pass
                

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.player.x -= 1 * self.player.speed
        if keys[pygame.K_s]:
            self.player.y += 1 * self.player.speed
        if keys[pygame.K_d]:
            self.player.x += 1 * self.player.speed
        if keys[pygame.K_w]:
            self.player.y -= 1 * self.player.speed
        self.player.rect.x = self.player.x
        self.player.rect.y = self.player.y

    def draw(self, screen):
        camera_offset = self.camera.calculate_offset(self.player.rect.center)
        self.renderer.draw_world(screen, self.tiles, self.player, camera_offset)
