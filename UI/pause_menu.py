import pygame
from UI.button import Button

# Pause screen: tracks paused/unpaused, listens for ESC,
# and draws a dim overlay with "Paused" text when paused.
class PauseMenu:
    def __init__(self, screen):
        self.screen = screen        # the game window to draw onto
        self.is_paused = False      # game starts unpaused

        # Screen-sized surface with per-pixel transparency (SRCALPHA),
        # filled black at alpha 128 (~50%) so the game shows through dimmed
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 128))  # Semi-transparent black overlay
        
        # Render "Paused" once with pygame's built-in font (None), size 48, white.
        # Will change the font later once we have a better font to use. The text is centered on the screen.
        self.font = pygame.font.Font(None, 48)
        self.text_surface = self.font.render("Paused", True, (255, 255, 255))
        

        # Position the text so its center matches the screen's center
        self.text_rect = self.text_surface.get_rect(center=(screen.get_rect().center))

        # loads the music that will play during paused
        #pygame.mixer.music.load("sfx/elevator.mp3")

        # Buttons: Resume/Quit show while paused, Pause shows in the top-left while playing
        cx, cy = screen.get_rect().center
        self.resume_button = Button("Resume", (cx, cy + 60))
        self.restart_button = Button("Restart", (cx, cy + 120))
        self.menu_button = Button("Menu", (cx, cy + 180))
        self.quit_button = Button("Quit", (cx, cy + 240))
        self.go_to_menu = False  # main.py checks this and switches screens if True. Set to True when the Menu button is clicked.
        self.restart = False  # main.py checks this and restarts the game if True. Set to True when the Restart button is clicked.


    # Called for every event in main.py's event loop.
    # ESC flips the pause state: paused -> unpaused, unpaused -> paused.
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.is_paused = not self.is_paused
        elif self.is_paused:
            if self.resume_button.is_clicked(event):
                self.is_paused = False
            elif self.restart_button.is_clicked(event):
                self.is_paused = False
                self.restart = True  # main.py does the actual reset
            elif self.menu_button.is_clicked(event):
                self.is_paused = False 
                self.go_to_menu = True  # main.py will switch to the main menu on the next frame
            elif self.quit_button.is_clicked(event):
                pygame.event.post(pygame.event.Event(pygame.QUIT))  # main.py's QUIT handling shuts down

    # Draws the pause overlay and text if the game is paused.
    def draw(self):
        if not self.is_paused:
            return
        self.screen.blit(self.overlay)                          # dim the whole screen
        self.screen.blit(self.text_surface, self.text_rect)     # "Paused" on top
        self.resume_button.draw(self.screen)
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        self.quit_button.draw(self.screen)