from settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Camera:

    def calculate_offset(self,pos):
        x, y = pos
        x -= SCREEN_WIDTH // 2
        y -= SCREEN_HEIGHT // 2
        return x,y
