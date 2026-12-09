import pygame
from os.path import join
from UI.button import Button

# "Level Complete!" screen: a dark overlay over the frozen level, the
# title, and Level Select / Main Menu buttons. MenuManager shows it
# when every coin is collected. Like the other menus, it only reports
# which button was clicked.
# The old "Press Esc for Restart or Menu" hint is commented out below,
# not deleted, so it can be restored by uncommenting four lines.
class WinScreen:
    def __init__(self, screen):
        self.screen = screen
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 160))

        cx, cy = screen.get_rect().center

        # Same Silkscreen title font and cream color as the other menus.
        title_font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        #hint_font = pygame.font.Font(None, 28)
        self.title = title_font.render("Level Complete!", False, (255, 244, 215))
        #self.hint = hint_font.render("Press Esc for Restart or Menu", True, (255, 255, 255))
        self.lvl_select_button = Button("Level Select", (cx, cy + 60))
        self.main_menu_button = Button("Main Menu", (cx, cy + 120))

        # Same point as (cx, cy). Kept from the original layout so the
        # commented-out hint line below still works if it is restored.
        center_x, center_y = screen.get_rect().center
        self.title_rect = self.title.get_rect(center=(center_x, center_y - 18))
        #self.hint_rect = self.hint.get_rect(center=(center_x, center_y + 30))

    # Called by MenuManager for every event while this screen is
    # showing. Returns "level_select", "menu" or None. "menu" matches
    # the death screen, so both share one branch in MenuManager.
    def handle_event(self, event):
        if self.lvl_select_button.is_clicked(event):
            return "level_select"
        elif self.main_menu_button.is_clicked(event):
            return "menu"
        return None

    # Draws the overlay, title and buttons over the frozen level.
    def draw(self):
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.title, self.title_rect)
        #self.screen.blit(self.hint, self.hint_rect)
        self.lvl_select_button.draw(self.screen)
        self.main_menu_button.draw(self.screen)