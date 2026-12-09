import pygame
from UI.main_menu import MainMenu
from UI.settings import MainSettings
from UI.try_again import TryAgain
from UI.win_screen import WinScreen


# State machine for the full-screen menus.
# self.state names the screen that is showing:
#   "main_menu" - the title screen
#   "settings"  - the settings screen
#   "you_died"  - the death screen, over a snapshot of the level
#   "level_complete" - the win screen, over a snapshot of the level
#   "closed"    - no menu (level select or a level is on screen)
# The screens only report what was clicked. Every decision about the
# next screen, the music and quitting is made here.
class MenuManager:
    def __init__(self, screen, background, pause_menu):
        self.screen = screen

        # Both screens get the cave background. PauseMenu makes its own
        # MainSettings with None instead, so it can draw over a level.
        self.main_menu = MainMenu(screen, background)
        self.settings = MainSettings(screen, background)
        self.try_again = TryAgain(screen)
        self.win_screen = WinScreen(screen)

        # The death and win screens reuse the pause menu's restart and
        # go_to_menu flags, so main.py's existing code does the work.
        self.pause_menu = pause_menu
        self.frozen_level = None    # snapshot of the screen at death or win

        # Set by the win screen's Level Select button: after main.py
        # leaves the level, skip the title screen (see show_main_menu).
        self.skip_title_screen = False
        self.state = "main_menu"    # the game starts on the main menu

    # main.py checks this every frame. While a menu is showing, events
    # come here and the rest of main.py's game loop is skipped.
    def is_active(self):
        if self.state == "closed":
            return False
        return True

    # Called by main.py when level select's Back button or the pause
    # menu's Menu button sends the player back to the title screen,
    # and after main.py leaves a level for the death or win screen.
    # The win screen's Level Select button skips the title screen, so
    # main.py's level select shows instead ("closed" = no menu).
    def show_main_menu(self):
        if self.skip_title_screen:
            self.skip_title_screen = False
            self.state = "closed"
        else:
            self.state = "main_menu"

    # Called by main.py on the frame the player dies. The snapshot keeps
    # the level visible, frozen, behind the death screen's red tint.
    def show_death_screen(self):
        self.frozen_level = self.screen.copy()
        self.state = "you_died"

    # Called by main.py on the frame every coin is collected. Same
    # frozen snapshot idea as the death screen.
    def show_win_screen(self):
        self.frozen_level = self.screen.copy()
        self.state = "level_complete"

    # Same two-step pattern as PauseMenu.handle_event.
    # Step 1: only the screen that is showing gets the event, and it
    # returns the name of what was clicked, or None.
    # Step 2: one flat if/elif decides what that click does.
    def handle_event(self, event):
        clicked = None
        if self.state == "main_menu":
            clicked = self.main_menu.handle_event(event)
        elif self.state == "settings":
            clicked = self.settings.handle_event(event)
        elif self.state == "you_died":
            clicked = self.try_again.handle_event(event)
        elif self.state == "level_complete":
            clicked = self.win_screen.handle_event(event)

        if clicked == "start":
            # "closed" hands control back to main.py, which then shows
            # level select.
            self.state = "closed"
        elif clicked == "settings":
            # Play the elevator music so the Music buttons can be heard.
            # PauseMenu already loaded the track when setup.py ran.
            self.state = "settings"
            pygame.mixer.music.play(-1)
        elif clicked == "back":
            self.state = "main_menu"
            pygame.mixer.music.stop()
        elif clicked == "quit":
            # Post a QUIT event instead of closing here, so main.py's
            # loop shuts the game down the normal way.
            pygame.event.post(pygame.event.Event(pygame.QUIT))
        elif clicked == "restart":
            # main.py restarts the level when it sees the flag.
            self.state = "closed"
            self.pause_menu.restart = True
        elif clicked == "menu":
            # main.py leaves the level and shows the main menu.
            self.state = "closed"
            self.pause_menu.go_to_menu = True
        elif clicked == "level_select":
            # Leave the level the same way, but land on level select.
            self.state = "closed"
            self.skip_title_screen = True
            self.pause_menu.go_to_menu = True

    # Only the screen that is showing gets drawn.
    def draw(self):
        if self.state == "main_menu":
            self.main_menu.draw()
        elif self.state == "settings":
            self.settings.draw()
        elif self.state == "you_died":
            self.screen.blit(self.frozen_level, (0, 0))
            self.try_again.draw()
        elif self.state == "level_complete":
            self.screen.blit(self.frozen_level, (0, 0))
            self.win_screen.draw()