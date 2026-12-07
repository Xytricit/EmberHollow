import pygame


class Renderer:
    def draw_objects(self, screen, objects, camera_offset):
        offset_x, offset_y = camera_offset
        world_view = screen.get_rect().move(offset_x, offset_y)

        for world_object in objects:
            if world_view.colliderect(world_object.rect):
                world_object.draw(screen, camera_offset)

    def draw_world(self, screen, tiles, objects, player, camera_offset):
        offset_x, offset_y = camera_offset
        world_view = screen.get_rect().move(offset_x, offset_y)

        for tile in tiles:
            if world_view.colliderect(tile.rect):
                tile.draw(screen, camera_offset)

        self.draw_objects(screen, objects, camera_offset)
        player.draw(screen, camera_offset)