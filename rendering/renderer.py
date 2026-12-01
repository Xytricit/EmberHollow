import pygame


class Renderer:
    def draw_world(self, screen, tiles, player, camera_offset):
        offset_x, offset_y = camera_offset
        world_view = screen.get_rect().move(offset_x, offset_y)

        for tile in tiles:
            if world_view.colliderect(tile.rect):
                tile.draw(screen, camera_offset)

        player.draw(screen, camera_offset)