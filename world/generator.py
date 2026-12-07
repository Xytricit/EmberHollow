import random
from world.chunk import Chunk
from opensimplex import OpenSimplex


BIOME_DATA = {
    "Desert": {
        "ground": ["sand"],
        "objects": ["cactus", "rock"]
    },
    "Tundra":{
        "ground": ["snow", "ice"],
        "objects": ["rock","shrub"]
    },
    "Taiga" :{
        "ground": ["snow", "ice"],
        "objects": ["taiga_tree", "rock"]
    },
    "Grassland": {
        "ground": ["grass"],
        "objects": ["grassland_tree", "rock"]
    },
    "Temperate forest": {
        "ground": ["grass", "dirt"],
        "objects": ["forest_tree", "rock"]
    },
    "Tropical Rainforest": {
        "ground": ["grass", "dirt"],
        "objects": ["rainforest_tree", "rock"]
    }
}

class Generator:
    def __init__(self,seed):
        self.seed = seed
        random.seed(self.seed)
        self.scale = 0.08
        self.temp_noise = OpenSimplex(self.seed)
        self.moist_noise = OpenSimplex(self.seed + 1)

    def generate_chunk(self,chunk_x,chunk_y):
        chunk = Chunk(chunk_x,chunk_y,self.biome(chunk_x,chunk_y))
        chunk.ground_grid = self.generate_ground(chunk_x,chunk_y)
        chunk.object_grid = self.place_objects(chunk_x,chunk_y)
        return chunk

    def temperature(self,chunk_x,chunk_y):
        chunk_col = chunk_x // 16
        chunk_row = chunk_y // 9
        x = chunk_col * self.scale
        y = chunk_row * self.scale
        noise_value = self.temp_noise.noise2(x, y)
        return max(0, min(1, (noise_value + 1) / 2))


    def moisture(self,chunk_x,chunk_y):
        chunk_col = chunk_x // 16
        chunk_row = chunk_y // 9
        x = chunk_col * self.scale
        y = chunk_row * self.scale
        noise_value = self.moist_noise.noise2(x, y)
        return max(0, min(1, (noise_value + 1) / 2))
        

    def biome(self,chunk_x,chunk_y):
        temp = self.temperature(chunk_x,chunk_y)
        moisture = self.moisture(chunk_x,chunk_y)

        if 0 <= temp < 0.33 and 0 <= moisture < 0.5:
            return "Tundra"
        elif 0 <= temp < 0.33 and 0.5 <= moisture <= 1:
            return "Taiga"
        elif 0.33 <= temp < 0.67 and 0 <= moisture < 0.5:
            return "Grassland"
        elif 0.33 <= temp < 0.67 and 0.5 <= moisture <= 1:
            return "Temperate forest"
        elif 0.67 <= temp <= 1 and 0 <= moisture < 0.5:
            return "Desert"
        elif 0.67 <= temp <= 1 and 0.5 <= moisture <= 1:
            return "Tropical Rainforest"

    def query(self,chunk_x,chunk_y):
        self.selected = self.biome(chunk_x,chunk_y)
        return BIOME_DATA[self.selected]["ground"]


    def generate_ground(self,chunk_x,chunk_y):
        terrain_list = self.query(chunk_x,chunk_y)
        key = f"{self.seed}:{chunk_x}:{chunk_y}"
        chunk_rng = random.Random(key)

        if len(terrain_list) == 1:
            grid = []
            for i in range(9):
                row = [terrain_list[0]] * 16
                grid.append(row)
            return grid
        else:
            grid = []
            for i in range(9):
                row = []
                for j in range(16):
                    terrain_choice = chunk_rng.choices(terrain_list, weights=[80, 20], k=1)[0]
                    row.append(terrain_choice)
                grid.append(row)
            return grid

    def place_objects(self,chunk_x,chunk_y):
        key = f"{self.seed}:{chunk_x}:{chunk_y}:objects"
        chunk_rng = random.Random(key)
        def make_empty_object_grid(self):
            object_grid = []
            for i in range(9):
                row = []
                for j in range(16):
                    row.append("")
                object_grid.append(row)
            return object_grid
        object_grid =make_empty_object_grid(self)
        for i in range(9):
            for j in range(16):
                objects = BIOME_DATA[self.selected]["objects"]
                if self.selected == "Desert":
                    chance = 0.10
                if self.selected == "Tundra":
                    chance = 0.08
                if self.selected == "Taiga":
                    chance = 0.3
                if self.selected == "Grassland":
                    chance = 0.18
                if self.selected == "Temperate forest":
                    chance = 0.4 
                if self.selected == "Tropical Rainforest":
                    chance = 0.5               
                if chunk_rng.random() < chance:
                    object_choice = chunk_rng.choices(objects, weights=[65, 35], k=1)[0]
                    object_grid[i][j] = object_choice
        return object_grid
                    

