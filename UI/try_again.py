import pygame
from os.path import join
from UI.button import Button

# "You Died" screen, styled after Minecraft's death screen: a red tint
# over the frozen level, a big title with a drop shadow, and two wide
# buttons stacked under it. MenuManager shows it when the player dies.
# Like the other menus, it only reports which button was clicked.
class TryAgain:
    def __init__(self, screen):
        self.screen = screen

        # Screen-sized see-through layer tinted dark red, so the level
        # still shows through behind the title.
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((110, 20, 20, 128))


        # Render the title twice: white for the text, and dark gray for
        # the drop shadow (a quarter of white, the way Minecraft picks
        # its shadow color). Same Silkscreen font as the other titles.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("You Died!", False, (255, 255, 255))
        self.shadow_surface = self.font.render("You Died!", False, (63, 63, 63))

        # Positions are offsets from the screen center (cx, cy) =
        # (400, 360). The shadow sits 4px right of and below the title.
        cx, cy = screen.get_rect().center
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 60))
        self.shadow_rect = self.text_rect.move(4, 4)

        # Wide buttons stacked under the title, like Minecraft's
        # Respawn and Title Screen buttons.
        self.TryAgain_button = Button("Restart", (cx, cy + 60), (300, 50))
        #self.score_button = Button("Score: " + , (cx, cy + 120), (300, 50))
        self.menu_button = Button("Main Menu", (cx, cy + 125), (300, 50))


    # Called by MenuManager for every event while this screen is
    # showing. Returns "restart", "menu" or None.
    def handle_event(self, event):
        if self.TryAgain_button.is_clicked(event):
            return "restart"
        elif self.menu_button.is_clicked(event):
            return "menu"
        return None

    # Draws the death screen over the frozen level. The shadow goes
    # before the white title, so the title covers most of it.
    def draw(self):
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.shadow_surface, self.shadow_rect)
        self.screen.blit(self.text_surface, self.text_rect)
        self.TryAgain_button.draw(self.screen)
        self.menu_button.draw(self.screen)