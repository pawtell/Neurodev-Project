import pygame
from os.path import join
from UI.button import Button

# Main menu: the title screen, with Start, Settings and Quit buttons
# over the darkened cave background. It only reports which button was
# clicked; MenuManager decides what each one does and when this
# screen is showing.
class MainMenu:
    def __init__(self, screen, background):
        self.screen = screen        # the game window to draw onto
        self.background = background

        # Darken the cave so the title and buttons are easy to read.
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((4, 13, 24, 112))

        # Render the title once, in the same Silkscreen font as the HUD.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("Neurodev's Game", False, (255, 244, 215))

        # There is no layout manager, so positions are offsets from the
        # screen center (cx, cy) = (400, 360): the title at y 300, then
        # one column of buttons, 60px apart, at 420, 480 and 540.
        cx, cy = screen.get_rect().center
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 60))

        self.start_button = Button("Start", (cx, cy + 60))
        self.settings_button = Button("Settings", (cx, cy + 120))
        self.quit_button = Button("Quit", (cx, cy + 180))


    # Called by MenuManager for every event while this screen is
    # showing. Returns "start", "settings", "quit" or None.
    def handle_event(self, event):
        if self.start_button.is_clicked(event):
            return "start"
        elif self.settings_button.is_clicked(event):
            return "settings"
        elif self.quit_button.is_clicked(event):
            return "quit"
        return None

    # Draws the title screen. Later blits cover earlier ones, so the
    # cave and overlay go first and the title and buttons go on top.
    def draw(self):
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.text_surface, self.text_rect)
        self.start_button.draw(self.screen)
        self.settings_button.draw(self.screen)
        self.quit_button.draw(self.screen)