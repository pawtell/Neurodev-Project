import pygame

# A see-through rounded panel with a drop shadow, drawn behind a menu.
class Card:
    def __init__(self, rect):
        self.rect = rect
        self.shadow_rect = rect.move(6, 8)      # shadow sits a little lower and to the right
        shape = pygame.Rect(0, 0, rect.width, rect.height)  # (0, 0) = top-left of the small surfaces

        # Shadow: see-through black rounded rectangle.
        self.shadow = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(self.shadow, (0, 0, 0, 110), shape, border_radius=18)

        # Body: see-through dark fill with a faint cream border.
        self.body = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(self.body, (12, 20, 32, 215), shape, border_radius=18)
        pygame.draw.rect(self.body, (255, 244, 215, 90), shape, 2, border_radius=18)

    def draw(self, screen):
        screen.blit(self.shadow, self.shadow_rect)
        screen.blit(self.body, self.rect)