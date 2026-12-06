import pygame


class WinScreen:
    def __init__(self, screen):
        self.screen = screen
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 160))

        title_font = pygame.font.Font(None, 64)
        hint_font = pygame.font.Font(None, 28)
        self.title = title_font.render("Level Complete!", True, (255, 255, 255))
        self.hint = hint_font.render("Press Esc for Restart or Menu", True, (255, 255, 255))

        center_x, center_y = screen.get_rect().center
        self.title_rect = self.title.get_rect(center=(center_x, center_y - 18))
        self.hint_rect = self.hint.get_rect(center=(center_x, center_y + 30))

    def draw(self):
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.title, self.title_rect)
        self.screen.blit(self.hint, self.hint_rect)
