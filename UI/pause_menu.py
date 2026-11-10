import pygame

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


    # Called for every event in main.py's event loop.
    # ESC flips the pause state: paused -> unpaused, unpaused -> paused.
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.is_paused = not self.is_paused

        #if self.is_paused:
            #pygame.mixer.music.play(-1)
            #print("playing music")

        #elif not self.is_paused:
            #pygame.mixer.music.pause

    # Draws the pause overlay and text if the game is paused.
    def draw(self):
        if not self.is_paused:
            return               # not paused: draw nothing
        
        self.screen.blit(self.overlay)                          # dim the whole screen
        self.screen.blit(self.text_surface, self.text_rect)     # "Paused" on top

