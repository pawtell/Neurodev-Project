# Example file showing a basic pygame "game loop"
import pygame
from os.path import join # not needed for now, use for future font imports


def display_timer(screen, elapsed_time):
    font = pygame.font.Font(None, 32) # Create a font for rendering the timer text
    current_time = int(elapsed_time) 
    # current_time = (pygame.time.get_ticks() - start_time)  // 1000 # Calculate the current time in seconds since the game started
    text_surface = font.render(str(current_time), True, 'red') # Render the current time as text in red color
    text_rect = text_surface.get_frect(midbottom = (400, 50)) # Get the rectangle for the text surface, positioned at the bottom center
    screen.blit(text_surface, text_rect) # Draw the text on the screen
    pygame.draw.rect(screen, 'red', text_rect.inflate(20, 20).move(0, -2), 5, 10) # Draw a red rectangle around the timer text