import pygame
from os.path import join
from UI.button import Button
from UI.main_settings import MainSettings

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
        
        # Render "Paused" once using the same Silkscreen font as the HUD.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("Paused", False, (255, 244, 215))
        

        # Position the text so its center matches the screen's center
        cx, cy = screen.get_rect().center
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 60))

        

        # Buttons: Resume/Quit show while paused, Pause shows in the top-left while playing
        cx, cy = screen.get_rect().center
        self.resume_button = Button("Resume", (cx, cy + 60))
        self.restart_button = Button("Restart", (cx, cy + 120))
        self.settings_button = Button("Settings", (cx, cy + 180))
        self.menu_button = Button("Menu", (cx, cy + 240))
        self.quit_button = Button("Quit", (cx, cy + 300))
        self.go_to_menu = False  # main.py checks this and switches screens if True. Set to True when the Menu button is clicked.
        self.restart = False  # main.py checks this and restarts the game if True. Set to True when the Restart button is clicked.
        self.showing_settings = False  # True when the pause settings screen is open. While True, only the settings screen gets events.
        self.settings = MainSettings(screen, None)  # pause settings screen. Pass None for background so the frozen game shows through instead of the cave.
        pygame.mixer.music.load(join('sfx', 'elevator.mp3'))  # load the pause music

    # Pauses the game and starts the pause music.
    def pause(self):
        self.is_paused = True
        pygame.mixer.music.play(-1)  # loop the pause music indefinitely

    # Unpauses the game and stops the pause music.
    def unpause(self):
        self.is_paused = False
        pygame.mixer.music.stop()  # stop the pause music

    # Called for every event in main.py's event loop.
    # ESC flips the pause state: paused -> unpaused, unpaused -> paused.
    def handle_event(self, event):
        # While settings is open, only settings gets the event.
        if self.showing_settings:
            clicked = self.settings.handle_event(event)
            if clicked == "back":
                self.showing_settings = False
            return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.is_paused:
                self.unpause()
            else:
                self.pause()
        elif self.is_paused:
            if self.resume_button.is_clicked(event):
                self.unpause()
            elif self.restart_button.is_clicked(event):
                self.unpause()  # unpause before restarting so the game doesn't immediately pause again
                self.restart = True  # main.py does the actual reset
            elif self.settings_button.is_clicked(event):
                self.showing_settings = True # main.py will open pause settings; the game stays paused
            elif self.menu_button.is_clicked(event):
                self.unpause()
                self.go_to_menu = True  # main.py will switch to the main menu on the next frame
            elif self.quit_button.is_clicked(event):
                pygame.event.post(pygame.event.Event(pygame.QUIT))  # main.py's QUIT handling shuts down

    # Draws the pause overlay and text if the game is paused.
    def draw(self):
        if not self.is_paused:
            return
        self.screen.blit(self.overlay)                          # dim the whole screen
        if self.showing_settings:
            self.settings.draw()                                # draw the pause settings screen
            return
        self.screen.blit(self.text_surface, self.text_rect)     # "Paused" on top
        self.resume_button.draw(self.screen)
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        self.quit_button.draw(self.screen)
        self.settings_button.draw(self.screen)