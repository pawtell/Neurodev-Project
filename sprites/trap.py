import pygame
from os.path import join


class Trap(pygame.sprite.Sprite):
    def __init__(self, surf, x_pos, y_pos, tile_size, groups):
        super().__init__(groups)
        #self.image = pygame.transform.scale(surf, (40, 30))
        self.image = surf.subsurface((0, 20, 40, 20)).copy() #crop image, delete top 20 pixels of image

        self.rect = self.image.get_rect(
            bottomleft= (x_pos*tile_size, (y_pos+1)*tile_size)
        )

    def update(self):
        pass