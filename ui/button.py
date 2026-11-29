import pygame

class Button():
    def __init__(self, x, y , width, height, colour, text):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colour = colour
        self.button = pygame.Rect(self.x,self.y,self.width,self.height)
        self.font = pygame.font.Font(None,50)
        self.text = text

    def draw(self, screen):
        pygame.draw.rect(screen, self.colour ,self.button)
        label = self.font.render(self.text, True , (255, 255, 255))
        label_rect = label.get_rect(center=self.button.center)
        screen.blit(label,label_rect)

    def is_clicked(self,pos):
        return self.button.collidepoint(pos)
