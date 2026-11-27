#game class

import pygame
from settings import FPS_VALUE, SCREEN_HEIGHT, SCREEN_WIDTH, GAME_NAME

class Game:
    # Initialize Pygame
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_NAME)
        self.clock = pygame.time.Clock()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Fill the screen with a color (e.g., black)
            self.screen.fill((0, 0, 0))

            # Update the display
            pygame.display.flip()
            self.clock.tick(FPS_VALUE)
            print(self.clock.get_fps())
        pygame.quit()