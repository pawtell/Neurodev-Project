# Example file showing a basic pygame "game loop"
import pygame
from os.path import join # not needed for now, use for future font imports
pygame.font.init()
timer_font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 32) # Create a font for rendering the timer text

def display_timer(screen, elapsed_time, time_limit):
    current_time = int(elapsed_time) 
    text_surface = timer_font.render(str(time_limit - current_time), False, (240,240,240)) # Render the current time as text in red color
    text_rect = text_surface.get_frect(midbottom = (400, 50)) # Get the rectangle for the text surface, positioned at the bottom center
    screen.blit(text_surface, text_rect) # Draw the text on the screen
    pygame.draw.rect(screen, (240,240,240), text_rect.inflate(20, 20).move(0, -2), 5, 10) # Draw a red rectangle around the timer text