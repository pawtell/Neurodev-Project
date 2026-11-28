import pygame
from UI.button import Button
from maps import load_map

class lvlSel:
    def __init__(self,screen):
        self.screen = screen # game window to draw on
        self.state = True # state to track if drawn
        self.is_paused = True

        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 0))    # draw totally black screen

        cx, cy = screen.get_rect().center
        self.testlvl_button = Button("test lvl", (cx, cy +60))
        self.boxlvl_button = Button("box level", (cx, cy +125))


    def handle_event(self, event):
        if self.testlvl_button.is_clicked(event):
            map = load_map("maps/testmap40.tmx")
            return map
        elif self.boxlvl_button.is_clicked(event):
            map = load_map("maps/map_box.tmx")
            return map
            
    def draw(self):
        print("drawing screen")
        self.screen.blit(self.overlay)
        self.testlvl_button.draw(self.screen)
        self.boxlvl_button.draw(self.screen)