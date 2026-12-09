import pygame
from os.path import join
from UI.button import Button

class MainSettings:
    def __init__(self, screen, background):
        self.screen = screen
        self.active = False
        self.background = background

        # Darken the cave so the title and buttons are easy to read.
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((4, 13, 24, 112))

        # Render the title once using the same Silkscreen font as the HUD.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("Settings", False, (255, 244, 215))

        # Position the title above the screen's center
        cx, cy = screen.get_rect().center
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 60))

        # Buttons: Back goes back to main menu
        self.back_button = Button("Back", (cx, cy + 125))

    def handle_event(self, event):
        if not self.active:
            return
        if self.back_button.is_clicked(event):
            self.active = False
            self.back_to_menu = True

    def draw(self):
        if not self.active:
            return
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.text_surface, self.text_rect)     # title on top
        self.back_button.draw(self.screen)