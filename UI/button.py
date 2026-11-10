import pygame

# A clickable rectangle with a text label and a hover colour.
class Button:
    def __init__(self, text, center, size=(200, 50)):
        self.rect = pygame.Rect(0, 0, *size)
        self.rect.center = center
        font = pygame.font.Font(None, 32)
        self.label = font.render(text, True, (255, 255, 255))
        self.label_rect = self.label.get_rect(center=self.rect.center)

    # True if this event is a left click inside the button.
    def is_clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))

    def draw(self, screen):
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        color = (90, 90, 90) if hovered else (50, 50, 50)
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2, border_radius=8)
        screen.blit(self.label, self.label_rect)