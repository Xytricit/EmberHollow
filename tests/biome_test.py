from world.generator import Generator

gen = Generator(12345)

symbols = {
    "Tundra": "T",
    "Taiga": "A",
    "Grassland": "G",
    "Temperate forest": "F",
    "Desert": "D",
    "Tropical Rainforest": "R",
}

for y in range(0, 30 * 9, 9):
    row = ""
    for x in range(0, 60 * 16, 16):
        row += symbols[gen.biome(x, y)]
    print(row)