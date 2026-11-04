import pygame
from os.path import join


class Coin(pygame.sprite.Sprite):
    def __init__(self, surf, x_pos, y_pos, tile_size, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(
            width=24,
            height=24,
            bottomleft = (x_pos*tile_size+8, (y_pos+1)*tile_size-6))
    def update(self):  # we could pass "dt" == "delta time" to set timers and stuff as an argument
        pass