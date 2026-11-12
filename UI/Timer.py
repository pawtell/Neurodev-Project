import pygame
from os.path import join


class Timer:

    def __init__(self, time_limit):
        self.time_limit = time_limit
        self.elapsed_time = 0

        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 45)

    def update(self, dt):
        self.elapsed_time += dt  #update the self elapsed time. 

    def get_remaining_time(self):
        return max(0, self.time_limit - int(self.elapsed_time))  #if we are out of time, the max is 0. 

    def out_of_time(self):
        return self.elapsed_time >= self.time_limit

    def display(self, screen):
        remaining_time = self.get_remaining_time()
        text_surface = self.font.render(str(remaining_time), False, (209, 224, 212))
        text_rect = text_surface.get_frect(midbottom=(400, 45))
        pygame.draw.rect(screen, (107, 16, 16), text_rect.move(0,-5))
        screen.blit(text_surface, text_rect)

