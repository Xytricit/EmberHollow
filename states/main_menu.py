from states.state import State
from ui.button import Button
import pygame



class MainMenu(State):

    def __init__(self):
        self.quit_button = Button(300, 350, 200, 50, (255, 0, 255), "QUIT")
        self.single_player_button = Button(300, 250, 200, 50, (255, 0, 255), "Single Player")

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.quit_button.is_clicked(event.pos):
                    return "Quit"
                if self.single_player_button.is_clicked(event.pos):
                    return "SinglePlayer"
    

    def update(self):
        pass


    def draw(self,screen):
        self.quit_button.draw(screen)
        self.single_player_button.draw(screen)
        