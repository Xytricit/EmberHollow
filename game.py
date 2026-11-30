#game class

import pygame
from settings import FPS_VALUE, SCREEN_HEIGHT, SCREEN_WIDTH, GAME_NAME
from states.main_menu import MainMenu
from states.world_select import WorldSelect
from states.playing import Playing


class Game:
    # Initialize Pygame
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_NAME)
        self.clock = pygame.time.Clock()
        self.state = MainMenu()

    def run(self):
        running = True
        while running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    running = False

            # Fill the screen with a color (e.g., black)
            self.screen.fill((0, 0, 0))

            result = self.state.handle_events(events)
            if result == "Quit":
                running = False
            elif result == "SinglePlayer":
                self.state = Playing()
                
            self.state.update()
            self.state.draw(self.screen)
            pygame.display.flip()
            self.clock.tick(FPS_VALUE)
            print(self.clock.get_fps())
        pygame.quit()