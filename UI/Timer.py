# Example file showing a basic pygame "game loop"
import pygame
from os.path import join


def display_timer(screen, start_time):
    font = pygame.font.Font(None, 32)
    current_time = (pygame.time.get_ticks() - start_time)  // 1000
    text_surface = font.render(str(current_time), True, 'red')
    text_rect = text_surface.get_frect(midbottom = (400, 50))
    screen.blit(text_surface, text_rect)
    pygame.draw.rect(screen, 'red', text_rect.inflate(20, 20).move(0, -2), 5, 10)


