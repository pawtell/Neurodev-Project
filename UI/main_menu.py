import pygame
from UI.button import Button

# Main menu: tracks whether the menu is open,
# and draws a black screen with the title and Start/Quit buttons.
class MainMenu:
    def __init__(self, screen):
        self.screen = screen        # the game window to draw onto
        self.active = True          # game starts on the main menu

        # Screen-sized surface, filled solid black (alpha 255)
        # so nothing behind the menu shows through
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 255))  # Solid black overlay

        # Render the title once with pygame's built-in font (None), size 72, white.
        self.font = pygame.font.Font(None, 72)
        self.text_surface = self.font.render("Neurodev's Game", True, (255, 255, 255))

        # Position the title above the screen's center
        cx, cy = screen.get_rect().center
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 60))

        # Buttons: Start goes to level select, Quit closes the game
        self.start_button = Button("Start", (cx, cy + 60))
        self.quit_button = Button("Quit", (cx, cy + 125))


    # Called for every event in main.py's event loop.
    # Start closes the menu; Quit shuts the game down.
    def handle_event(self, event):
        if not self.active:
            return
        if self.start_button.is_clicked(event):
            self.active = False
        elif self.quit_button.is_clicked(event):
            pygame.event.post(pygame.event.Event(pygame.QUIT))  # main.py's QUIT handling shuts down

    # Draws the menu if it's open.
    def draw(self):
        if not self.active:
            return
        self.screen.blit(self.overlay)                          # black out the whole screen
        self.screen.blit(self.text_surface, self.text_rect)     # title on top
        self.start_button.draw(self.screen)
        self.quit_button.draw(self.screen)