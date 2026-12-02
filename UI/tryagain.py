import pygame
from UI.button import Button
from logic import *
from sprites.player import player

class TryAgain:
    def __init__(self, screen):
        self.screen = screen
        self.state = None

        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 128))  # Semi-transparent black overlay


        self.font = pygame.font.Font(None, 48)
        self.text_surface = self.font.render("Try Again?", True, (255, 255, 255))

        self.text_rect = self.text_surface.get_rect(center=(screen.get_rect().center))
        cx, cy = screen.get_rect().center

        self.TryAgain_button = Button("Try Again", (cx, cy + 60))
        self.quit_button = Button("Quit", (cx, cy + 125))


def handle_event(self, event):
    pass
    #if player_sprite.is_dead:
        # tryagain.draw(screen)

def draw(self):
    pass