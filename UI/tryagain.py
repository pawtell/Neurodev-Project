import pygame
from UI.button import Button

class TryAgain:
    def __init__(self, screen):
        self.screen
        self.state = None

        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 128))  # Semi-transparent black overlay


        self.font = pygame.font.Font(None, 48)
        self.text_surface = self.font.render("Try Again?", True, (255, 255, 255))

        