from UI.main_menu import MainMenu
from UI.main_settings import MainSettings


# State machine for the menu screens.
# self.state holds the name of the screen that is showing:
#   "main_menu" - the title screen
#   "settings"  - the settings screen
#   "closed"    - no menu is showing (level select or the game is on screen)
class MenuManager:
    def __init__(self, screen, background):
        self.main_menu = MainMenu(screen, background)
        self.settings = MainSettings(screen, background)
        self.state = "main_menu"    # the game starts on the main menu

    # True while any menu screen is showing.
    def is_active(self):
        if self.state == "closed":
            return False
        return True

    # Used by the pause menu's Menu button in main.py.
    def show_main_menu(self):
        self.state = "main_menu"

    # Step 1: only the screen that is showing gets the event.
    # Step 2: what was clicked decides the next state.
    def handle_event(self, event):
        clicked = None
        if self.state == "main_menu":
            clicked = self.main_menu.handle_event(event)
        elif self.state == "settings":
            clicked = self.settings.handle_event(event)

        if clicked == "start":
            self.state = "closed"
        elif clicked == "settings":
            self.state = "settings"
        elif clicked == "back":
            self.state = "main_menu"

    # Only the screen that is showing gets drawn.
    def draw(self):
        if self.state == "main_menu":
            self.main_menu.draw()
        elif self.state == "settings":
            self.settings.draw()