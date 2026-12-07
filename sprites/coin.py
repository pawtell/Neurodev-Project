import pygame
from os.path import join


class Coin(pygame.sprite.Sprite):
    def __init__(self, coin_surf, position, groups):
        super().__init__(groups)
        self.image = coin_surf
        self.rect = self.image.get_frect(topleft=position)
        self.is_collected = False
