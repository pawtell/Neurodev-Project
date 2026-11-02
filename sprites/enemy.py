import pygame
from os.path import join


class Enemy(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        #self.image = pygame.image.load(join('images', 'enemyfile.png'))  # REQUIRED: surface
        #self.rect = self.image.get_frect(center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2))  # REQUIRED: rect
    def update(self):
        pass