import pygame
from os.path import join


class CoinCounter:

    def __init__(self, coins_collected):
        self.coins_collected = coins_collected
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 45)

    def update(self, coin_collected):
        self.coins_collected += coin_collected

    def display(self, screen, total_coins):
        text_surface = self.font.render(str(self.coins_collected)+"/"+str(total_coins), False, (107, 16, 16))
        text_rect = text_surface.get_frect(midbottom=(310, 45))
        # pygame.draw.rect(screen, (107, 16, 16), text_rect.move(0,-5))
        screen.blit(text_surface, text_rect)

