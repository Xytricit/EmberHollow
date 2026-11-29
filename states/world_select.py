from states.state import State
import pygame
from ui.button import Button

class WorldSelect(State):
        
    def __init__(self):
             self.create_world_button = Button(300, 350, 200, 50, (255, 0, 255), "Create World")
             self.play_button = Button(300, 250, 200, 50, (255, 0, 255), "Play")

    
    def handle_events(self, events):
                for event in events:
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if self.create_world_button.is_clicked(event.pos):
                              return "Create"
                        if self.play_button.is_clicked(event.pos):
                               return "Play"
    
    def update(self):
          pass

    def draw(self,screen):
            self.create_world_button.draw(screen)
            self.play_button.draw(screen)
 