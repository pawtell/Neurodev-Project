

class Tiles(pygame.sprite.Sprite):
    def __init__(self,pos,surf,groups):
        self.image = surf
        self.rect = self.image.get_frect(topleft = pos)
