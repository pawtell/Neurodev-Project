import pygame
from os.path import join


class Trap(pygame.sprite.Sprite):
    def __init__(self, surf, x_pos, y_pos, tile_size, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_rect(
            width=40,
            height=20,
            bottomleft= (x_pos*tile_size, y_pos*tile_size+20)
        )  #just get the whole 40x40png file and then resize.. to 40x20
    #def update(self):  # we could pass "dt" == "delta time" to set timers and stuff as an argument
    #    pass