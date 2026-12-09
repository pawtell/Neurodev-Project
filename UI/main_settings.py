import pygame
from os.path import join
from UI.button import Button

class MainSettings:
    def __init__(self, screen, background):
        self.screen = screen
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

    # Called by MenuManager for every event while this screen is showing.
    # Returns the name of the button that was clicked, or None.
    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            return "back"
        return None

    # Draws the settings screen. Used by MenuManager and by PauseMenu.
    def draw(self):
        # The pause menu passes None for background, so the frozen game shows through instead of the cave.
        if self.background is not None:
            self.screen.blit(self.background, (0, 0))
            self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.text_surface, self.text_rect)     # title on top
        self.back_button.draw(self.screen)