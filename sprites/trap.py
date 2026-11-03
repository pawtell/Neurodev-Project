import pygame
from os.path import join


class Coin(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(topleft = pos)
    #def update(self):  # we could pass "dt" == "delta time" to set timers and stuff as an argument
    #    pass