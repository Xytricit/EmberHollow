from systems.collision import Collision
from settings import TILE_SIZE
from world.generator import Generator

class World:
    def __init__(self, seed):
        self.chunk_loaded = []
        self.generator = Generator(seed)
        self.current_center_chunk_load = True
        self.loaded_chunks = []

    def find_central_chunk(self, player_posx, player_posy):
        tile_x = player_posx // TILE_SIZE
        tile_y = player_posy // TILE_SIZE

        chunk_x = (tile_x // 16) * 16
        chunk_y = (tile_y // 9) * 9

        return chunk_x, chunk_y

    def update_chunks(self, chunk_x, chunk_y):
        if self.current_center_chunk_load == True:
            self.chunk_loaded = [
                (chunk_x - 16, chunk_y - 9),
                (chunk_x,      chunk_y - 9),
                (chunk_x + 16, chunk_y - 9),
                (chunk_x - 16, chunk_y),
                (chunk_x,      chunk_y),
                (chunk_x + 16, chunk_y),
                (chunk_x - 16, chunk_y + 9),
                (chunk_x,      chunk_y + 9),
                (chunk_x + 16, chunk_y + 9),
            ]
            self.current_center_chunk_load = False
            self.old_chunk_x,self.old_chunk_y = chunk_x,chunk_y   
        elif self.current_center_chunk_load == False:
            dx = chunk_x - self.old_chunk_x
            dy = chunk_y - self.old_chunk_y

            if dx < 0:
                # they went left
                self.chunk_loaded = [
                    (chunk_x - 16, self.old_chunk_y - 9), self.chunk_loaded[0], self.chunk_loaded[1],
                    (chunk_x - 16, self.old_chunk_y),     self.chunk_loaded[3], self.chunk_loaded[4],
                    (chunk_x - 16, self.old_chunk_y + 9), self.chunk_loaded[6], self.chunk_loaded[7],
                ]
            elif dx > 0:
                # they went right
                self.chunk_loaded = [
                    self.chunk_loaded[1], self.chunk_loaded[2], (chunk_x + 16, self.old_chunk_y - 9),
                    self.chunk_loaded[4], self.chunk_loaded[5], (chunk_x + 16, self.old_chunk_y),
                    self.chunk_loaded[7], self.chunk_loaded[8], (chunk_x + 16, self.old_chunk_y + 9),
                ]

            if dy < 0:
                # they went up
                self.chunk_loaded = [
                    (chunk_x - 16, chunk_y - 9),
                    (chunk_x,      chunk_y - 9),
                    (chunk_x + 16, chunk_y - 9),
                    self.chunk_loaded[0],
                    self.chunk_loaded[1],
                    self.chunk_loaded[2],
                    self.chunk_loaded[3],
                    self.chunk_loaded[4],
                    self.chunk_loaded[5],
                ]
            elif dy > 0:
                # they went down
                self.chunk_loaded = [
                    self.chunk_loaded[3],
                    self.chunk_loaded[4],
                    self.chunk_loaded[5],
                    self.chunk_loaded[6],
                    self.chunk_loaded[7],
                    self.chunk_loaded[8],
                    (chunk_x - 16, chunk_y + 9),
                    (chunk_x,      chunk_y + 9),
                    (chunk_x + 16, chunk_y + 9),
                ]

            self.old_chunk_x, self.old_chunk_y = chunk_x, chunk_y

        self.generate_chunks()

    def generate_chunks(self):
        old_chunks = self.loaded_chunks
        generation_order = list(self.chunk_loaded)
        if not old_chunks and self.chunk_loaded:
            center_chunk = self.chunk_loaded[4]
            generation_order = [center_chunk] + [
                coordinates
                for coordinates in self.chunk_loaded
                if coordinates != center_chunk
            ]

        chunks_by_coordinates = {}
        for chunk_x, chunk_y in generation_order:
            chunk_found = False
            for old_chunk in old_chunks:
                if old_chunk.x == chunk_x and old_chunk.y == chunk_y:
                    chunks_by_coordinates[(chunk_x, chunk_y)] = old_chunk
                    chunk_found = True
                    break

            if chunk_found == False:
                chunk = self.generator.generate_chunk(chunk_x, chunk_y)
                chunks_by_coordinates[(chunk_x, chunk_y)] = chunk

        self.loaded_chunks = [
            chunks_by_coordinates[coordinates]
            for coordinates in self.chunk_loaded
        ]