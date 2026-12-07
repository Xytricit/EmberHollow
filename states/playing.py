from states.state import State
from world.tile import Tile
from settings import TILE_SIZE,TERRAIN_PROPERTIES
from entities.player import Player
from rendering.camera import Camera
from rendering.renderer import Renderer
import pygame
from world.world import World
from objects.rock import Rock
from objects.structure import Structure
from objects.tree import Tree


seed = 12345678 
OBJECT_COLOURS = {
    "cactus": (34, 139, 34),
    "rock": (105, 105, 105),
    "shrub": (85, 107, 47),
    "taiga_tree": (0, 100, 0),
    "grassland_tree": (107, 142, 35),
    "forest_tree": (34, 139, 34),
    "rainforest_tree": (0, 80, 40),
}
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





class Playing(State):
    def __init__(self):
        self.player = Player(0,0,40,80,3,100,20,20,37)
        self.camera = Camera()
        self.renderer = Renderer()
        self.tiles = []
        self.objects = []
        self.world = World(seed)
        self.current_center_chunk = None

    def update_tiles(self):
        #turn generated ground names into tiles the renderer can draw
        self.tiles = []
        for chunk in self.world.loaded_chunks:
            for row, terrain_row in enumerate(chunk.ground_grid):
                for column, terrain in enumerate(terrain_row):
                    walkable, colour = TERRAIN_PROPERTIES[terrain]
                    self.tiles.append(
                        Tile(
                            (chunk.x + column) * TILE_SIZE,
                            (chunk.y + row) * TILE_SIZE,
                            TILE_SIZE,
                            TILE_SIZE,
                            terrain,
                            walkable,
                            colour,
                        )
                    )

    def update_objects(self):
        self.objects = []
        for chunk in self.world.loaded_chunks:
            for row, object_row in enumerate(chunk.object_grid):
                for column, object_name in enumerate(object_row):
                    if not object_name:
                        continue

                    tile_x = (chunk.x + column) * TILE_SIZE
                    tile_y = (chunk.y + row) * TILE_SIZE
                    terrain = chunk.ground_grid[row][column]
                    colour = OBJECT_COLOURS[object_name]

                    if object_name == "rock":
                        world_object = Rock(
                            tile_x + 20, tile_y + 44, 40, 28,
                            colour, terrain, [],
                        )
                    elif object_name == "cactus":
                        world_object = Structure(
                            tile_x + 28, tile_y + 8, 24, 64,
                            colour, terrain,
                        )
                    elif object_name == "shrub":
                        world_object = Structure(
                            tile_x + 16, tile_y + 44, 48, 36,
                            colour, terrain,
                        )
                    else:
                        world_object = Tree(
                            tile_x + 16, tile_y + 8, 48, 72,
                            colour, terrain, [],
                        )
                    self.objects.append(world_object)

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

        chunk_x, chunk_y = self.world.find_central_chunk(self.player.x, self.player.y)
        if (chunk_x, chunk_y) != self.current_center_chunk:
            #update the generated area when the player enters a new chunk
            self.world.update_chunks(chunk_x, chunk_y)
            self.current_center_chunk = (chunk_x, chunk_y)
            self.update_tiles()
            self.update_objects()

    def draw(self, screen):
        camera_offset = self.camera.calculate_offset(self.player.rect.center)
        self.renderer.draw_world(
            screen,
            self.tiles,
            self.objects,
            self.player,
            camera_offset,
        )
