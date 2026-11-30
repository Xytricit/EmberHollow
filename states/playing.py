from states.state import State
from world.tile import Tile
from settings import TILE_SIZE

terrain_grid = [
    ["grass", "grass", "water", "water"],
    ["grass", "sand",  "water", "water"],
    ["grass", "sand",  "grass", "grass"],
    ["rock",  "grass", "grass", "rock"]
]


TERRAIN_PROPERTIES = {
    "grass": (True, (34, 139, 34)),
    "sand": (True, (237, 201, 175)),
    "water": (False, (30, 144, 255)),
    "rock": (False, (105, 105, 105)),
}


class Playing(State):
    def __init__(self):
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
        pass

    def draw(self, screen):
        for tile in self.tiles:
            tile.draw(screen)
