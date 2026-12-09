import pygame
import game_settings
from os.path import join
from UI.button import Button
from UI.card import Card
from UI.settings import MainSettings

# Pause screen for a running level. ESC pauses and unpauses. While
# paused it dims the level, shows a card with five buttons, and plays
# the elevator music.
# main.py reads three things from here every frame: is_paused (stops
# gameplay), restart and go_to_menu. It sets the last two back to
# False after acting on them.
class PauseMenu:
    def __init__(self, screen):
        self.screen = screen        # the game window to draw onto
        self.is_paused = False

        # Screen-sized see-through layer (SRCALPHA), filled black at
        # alpha 128 (about 50%), so the frozen level shows through dim.
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 128))
        
        # Render "Paused" once, in the same Silkscreen font as the HUD.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("Paused", False, (255, 244, 215))

        # There is no layout manager, so every position is an offset
        # from the screen center (cx, cy) = (400, 360). The card is
        # centered, with the title near its top.
        cx, cy = screen.get_rect().center
        card_rect = pygame.Rect(0, 0, 380, 460)
        card_rect.center = (cx, cy)
        self.card = Card(card_rect)
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 170))

        # Buttons: one column, 60px apart, all the default size.
        self.resume_button = Button("Resume", (cx, cy - 55))
        self.restart_button = Button("Restart", (cx, cy + 5))
        self.settings_button = Button("Settings", (cx, cy + 65))
        self.menu_button = Button("Menu", (cx, cy + 125))
        self.quit_button = Button("Quit", (cx, cy + 185))

        # Flags for main.py: go back to the main menu, or restart the
        # level (from the Restart button or a difficulty change).
        self.go_to_menu = False
        self.restart = False

        # True while settings is open on top of the pause menu. Only
        # settings gets events then, so ESC is ignored until Back.
        self.showing_settings = False

        # The difficulty when settings was opened. Comparing it on Back
        # tells us whether the level has to restart.
        self.difficulty_before = game_settings.difficulty

        # None as the background makes settings draw a card over the
        # frozen level instead of the cave.
        self.settings = MainSettings(screen, None)

        # Loaded once, here. MenuManager also plays this same track
        # while the main-menu settings screen is open.
        pygame.mixer.music.load(join('sfx', 'elevator.mp3'))

    # Pauses the game and loops the pause music (-1 = repeat forever).
    def pause(self):
        self.is_paused = True
        pygame.mixer.music.play(-1)

    # Unpauses the game and stops the pause music.
    def unpause(self):
        self.is_paused = False
        pygame.mixer.music.stop()

    # Called by main.py for every event while a level is running.
    # Works like MenuManager: step 1 turns the event into a name for
    # what was clicked or pressed, and step 2 acts on that name.
    def handle_event(self, event):
        # Step 1: while settings is open, only settings gets the event.
        # ESC is checked before the buttons because it must also work
        # while the game is running; that is how the player pauses.
        clicked = None
        if self.showing_settings:
            clicked = self.settings.handle_event(event)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            clicked = "esc"
        elif self.is_paused:
            clicked = self.clicked_button(event)

        # Step 2: one flat if/elif. When two branches share a name, the
        # more specific one must come first, or it would never run.
        if clicked == "esc" and self.is_paused:
            self.unpause()
        elif clicked == "esc":
            self.pause()
        elif clicked == "resume":
            self.unpause()
        elif clicked == "restart":
            # Unpause first so the restarted level starts running.
            # main.py does the actual reset when it sees the flag.
            self.unpause()
            self.restart = True
        elif clicked == "settings":
            self.showing_settings = True
            self.difficulty_before = game_settings.difficulty
        elif clicked == "back" and game_settings.difficulty != self.difficulty_before:
            # A new difficulty restarts the level. The game stays
            # paused so the player can press Resume when ready.
            self.showing_settings = False
            self.restart = True
        elif clicked == "back":
            self.showing_settings = False
        elif clicked == "menu":
            self.unpause()
            self.go_to_menu = True
        elif clicked == "quit":
            # Post a QUIT event instead of closing here, so main.py's
            # loop shuts the game down the normal way.
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    # Returns the name of the pause button that was clicked, or None.
    # Same shape as MainMenu.handle_event.
    def clicked_button(self, event):
        if self.resume_button.is_clicked(event):
            return "resume"
        elif self.restart_button.is_clicked(event):
            return "restart"
        elif self.settings_button.is_clicked(event):
            return "settings"
        elif self.menu_button.is_clicked(event):
            return "menu"
        elif self.quit_button.is_clicked(event):
            return "quit"
        return None

    # Draws the pause screen while paused. Later blits cover earlier
    # ones: the dim overlay first, then either the settings screen or
    # the card with the title and buttons on top of it.
    def draw(self):
        if not self.is_paused:
            return
        self.screen.blit(self.overlay)
        if self.showing_settings:
            self.settings.draw()
            return
        self.card.draw(self.screen)
        self.screen.blit(self.text_surface, self.text_rect)
        self.resume_button.draw(self.screen)
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        self.quit_button.draw(self.screen)
        self.settings_button.draw(self.screen)