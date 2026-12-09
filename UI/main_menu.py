import pygame
from os.path import join
from UI.button import Button
import UI.main_settings

# Main menu: tracks whether the menu is open,
# and draws the cave background with the title and Start/Quit buttons.
class MainMenu:
    def __init__(self, screen, background):
        self.screen = screen        # the game window to draw onto
        self.active = True          # game starts on the main menu
        self.background = background

        # Darken the cave so the title and buttons are easy to read.
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((4, 13, 24, 112))

        # Render the title once using the same Silkscreen font as the HUD.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("Neurodev's Game", False, (255, 244, 215))

        # Position the title above the screen's center
        cx, cy = screen.get_rect().center
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 60))

        # Buttons: Start goes to level select, Quit closes the game
        self.start_button = Button("Start", (cx, cy + 60))
        self.settings_button = Button("Settings", (cx, cy + 120))
        self.quit_button = Button("Quit", (cx, cy + 180))


    # Called for every event in main.py's event loop.
    # Start closes the menu; Quit shuts the game down.
    def handle_event(self, event):
        if not self.active:
            return
        if self.start_button.is_clicked(event):
            self.active = False
        elif self.settings_button.is_clicked(event):
            self.active = False
            self.open_settings = True
            pass
        elif self.quit_button.is_clicked(event):
            pygame.event.post(pygame.event.Event(pygame.QUIT))  # main.py's QUIT handling shuts down

    # Draws the menu if it's open.
    def draw(self):
        if not self.active:
            return
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.text_surface, self.text_rect)     # title on top
        self.start_button.draw(self.screen)
        self.settings_button.draw(self.screen)
        self.quit_button.draw(self.screen)
