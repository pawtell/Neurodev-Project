import pygame
from os.path import join


class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        #self.image = pygame.image.load(join('images', 'player.png'))  # REQUIRED: surface
        #self.rect = self.image.get_frect(center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2))  # REQUIRED: rect
        self.direction = pygame.math.Vector2()  #variable to store sprite's (x,y) direction, either 0 or 1

#sample code to move sprite left and right using arrow keys, 
#update has the argument 'delta time' abbreviated as 'dt' 
    # def update(self, dt):  #we can update the player movement inside the update method, no need for an updateMovement method..
    #     keys = pygame.key.get_pressed()  #list of map of keys, with bool values if pressed or not (pressed down works too)
    #     self.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])  #bool math, +1 move right, -1 move left, 0 no move
    #     self.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])  #bool math, +1 move down, -1 move up, 0 no move
    #     self.direction = self.direction.normalize() if self.direction else self.direction  #if direction is not empty or (0,0) movement at x=y =1
    #     self.rect.center += self.direction * self.speed * dt  # dt passed as argument